#!/usr/bin/env python3
"""Read-only, offline release verifier for 4Humanity-AI/OSH (Python 3.9+, stdlib only).

Checks:
  1. All packages under bin/<tool>/<platform>/ contain valid MANIFEST.sha256 & .asc,
     every listed payload file matches its SHA-256, and no symlinks/extra files exist.
  2. Every main binary hash matches both README.md (16-hex prefix) and BENCHMARKS.md
     (full 64-hex SHA-256), preventing stale documentation hashes.
  3. release-assets/SHA256SUMS.txt matches every archive present in release-assets/
     (unless --skip-archives is supplied).
  4. With --gpg, verifies all detached .asc signatures using KEYS/OSH-RELEASE-SIGNING-KEY.asc
     inside an isolated temporary GNUPGHOME and asserts the expected signing fingerprint.

Never executes OSH binaries, never makes network requests, and never modifies the repo.
Exit codes: 0 = all checks passed, 1 = integrity/consistency issue found.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

EXPECTED_KEY_FPR = "FA5CBC328A519DDD91A8399A21A4F7CD790E8686"

MAIN_BINARIES = [
    ("bin/osh-vault/windows-x86_64/", "osh-vault.exe"),
    ("bin/osh-vault/linux-x86_64/", "osh-vault"),
    ("bin/osh-vault/linux-aarch64/", "osh-vault"),
    ("bin/osh-vault/linux-aarch64-ascend910b/", "osh-vault"),
    ("bin/osh-vault/macos-arm64/", "osh-vault"),
    ("bin/osh-wgs/linux-x86_64/", "osh-wgs"),
    ("bin/osh-wgs/linux-aarch64/", "osh-wgs"),
    ("bin/osh-wgs/macos-arm64/", "osh-wgs"),
]


def is_ordinary(path: Path, is_dir: bool = False) -> bool:
    st = path.lstat()
    if getattr(st, "st_file_attributes", 0) & 0x400:  # Windows reparse point / symlink
        return False
    return (stat.S_ISDIR if is_dir else stat.S_ISREG)(st.st_mode)


def sha256_file(path: Path) -> str:
    if not is_ordinary(path):
        raise ValueError("non-regular file or symlink")
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def find_gpg() -> str:
    exe = shutil.which("gpg")
    if exe:
        return exe
    for candidate in (
        r"C:\Program Files\GnuPG\bin\gpg.exe",
        r"C:\Program Files (x86)\GnuPG\bin\gpg.exe",
    ):
        if Path(candidate).is_file():
            return candidate
    raise FileNotFoundError("gpg executable not found on PATH")


def verify_bin_packages(root: Path, issues: list[str]) -> tuple[int, dict[str, str]]:
    base = root / "bin"
    if not base.exists() or not is_ordinary(base, is_dir=True):
        issues.append("bin/ directory missing or not an ordinary directory")
        return 0, {}

    expected_files: dict[Path, str] = {}
    main_hashes: dict[str, str] = {}
    manifest_paths: list[Path] = []
    matched = 0

    for rel_dir, main_bin in MAIN_BINARIES:
        pkg_dir = root / rel_dir
        manifest = pkg_dir / "MANIFEST.sha256"
        sig = pkg_dir / "MANIFEST.sha256.asc"
        if not pkg_dir.exists() or not is_ordinary(pkg_dir, is_dir=True):
            issues.append(f"Missing package dir: {rel_dir}")
            continue
        if not manifest.exists() or not is_ordinary(manifest):
            issues.append(f"Missing MANIFEST.sha256: {rel_dir}")
            continue
        if not sig.exists() or not is_ordinary(sig):
            issues.append(f"Missing MANIFEST.sha256.asc: {rel_dir}")
            continue

        manifest_paths.append(manifest)
        expected_files[manifest] = "__MANIFEST__"
        expected_files[sig] = "__SIG__"

        raw = manifest.read_bytes()
        try:
            rows = raw.decode("ascii").splitlines()
        except UnicodeDecodeError as exc:
            issues.append(f"{rel_dir}MANIFEST.sha256: non-ASCII content ({exc})")
            continue

        pkg_entries: set[Path] = set()
        for row in rows:
            if not row.strip():
                continue
            parts = row.split("  ", 1)
            if len(parts) != 2:
                issues.append(f"{rel_dir}MANIFEST.sha256: malformed line {row!r}")
                continue
            digest, rel = parts[0].strip().lower(), parts[1].strip()
            if not re.fullmatch(r"[0-9a-f]{64}", digest):
                issues.append(f"{rel_dir}MANIFEST.sha256: invalid SHA-256 for {rel!r}")
                continue
            if not rel or any(c in rel for c in ("\\", ":")) or any(
                seg in ("", ".", "..") for seg in rel.split("/")
            ):
                issues.append(f"{rel_dir}MANIFEST.sha256: unsafe path {rel!r}")
                continue
            target = pkg_dir / rel
            if target in pkg_entries:
                issues.append(f"{rel_dir}MANIFEST.sha256: duplicate entry {rel!r}")
                continue
            pkg_entries.add(target)
            expected_files[target] = digest
            if rel == main_bin:
                main_hashes[rel_dir] = digest

        if rel_dir not in main_hashes:
            issues.append(f"{rel_dir}MANIFEST.sha256: missing main binary entry {main_bin}")

    allowed_dirs = {d for p in expected_files for d in p.parents if d == base or base in d.parents}

    def walk(directory: Path) -> None:
        nonlocal matched
        for entry in sorted(directory.iterdir()):
            try:
                if entry in allowed_dirs and is_ordinary(entry, is_dir=True):
                    walk(entry)
                elif entry not in expected_files:
                    issues.append(f"Unexpected entry under bin/: {entry.relative_to(root).as_posix()}")
                else:
                    exp = expected_files[entry]
                    if exp in ("__MANIFEST__", "__SIG__"):
                        if not is_ordinary(entry):
                            issues.append(f"Non-regular file: {entry.relative_to(root).as_posix()}")
                        continue
                    actual = sha256_file(entry)
                    if actual != exp:
                        issues.append(
                            f"SHA-256 mismatch: {entry.relative_to(root).as_posix()} "
                            f"(actual {actual[:16]} != manifest {exp[:16]})"
                        )
                    else:
                        matched += 1
            except (OSError, ValueError) as exc:
                issues.append(f"Inspect error for {entry.relative_to(root).as_posix()}: {exc}")

    walk(base)

    for target, exp in expected_files.items():
        if exp in ("__MANIFEST__", "__SIG__"):
            continue
        if not target.exists():
            issues.append(f"Missing payload file: {target.relative_to(root).as_posix()}")

    return matched, main_hashes


def verify_docs_parity(root: Path, main_hashes: dict[str, str], issues: list[str]) -> int:
    readme_path = root / "README.md"
    bench_path = root / "BENCHMARKS.md"
    checked = 0

    if not readme_path.is_file():
        issues.append("Missing README.md")
        return 0
    if not bench_path.is_file():
        issues.append("Missing BENCHMARKS.md")
        return 0

    readme = readme_path.read_text(encoding="utf-8")
    bench = bench_path.read_text(encoding="utf-8")

    for rel_dir, main_bin in MAIN_BINARIES:
        digest = main_hashes.get(rel_dir)
        if not digest:
            continue
        pref16 = digest[:16]
        if not re.search(rf"`{re.escape(rel_dir)}`[^\n]*`{re.escape(pref16)}`", readme):
            issues.append(f"README.md hash prefix mismatch for {rel_dir}{main_bin} (expected {pref16})")
        if not re.search(rf"`{re.escape(rel_dir)}`[^\n]*`{re.escape(digest)}`", bench):
            issues.append(f"BENCHMARKS.md full SHA-256 mismatch for {rel_dir}{main_bin} (expected {digest})")
        checked += 1

    return checked


def verify_release_archives(root: Path, issues: list[str]) -> tuple[int, list[tuple[Path, Path]]]:
    ra = root / "release-assets"
    sums_path = ra / "SHA256SUMS.txt"
    if not ra.is_dir() or not sums_path.is_file():
        issues.append("release-assets/SHA256SUMS.txt missing")
        return 0, []

    sig_pairs: list[tuple[Path, Path]] = []
    sums_sig = ra / "SHA256SUMS.txt.asc"
    if sums_sig.is_file():
        sig_pairs.append((sums_sig, sums_path))
    else:
        issues.append("Missing release-assets/SHA256SUMS.txt.asc")

    verified = 0
    for line in sums_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        parts = line.split()
        if len(parts) < 2:
            issues.append(f"SHA256SUMS.txt malformed line: {line!r}")
            continue
        digest, fname = parts[0].lower(), parts[1].lstrip("*")
        fpath = ra / fname
        if not fpath.is_file():
            issues.append(f"Missing release archive: release-assets/{fname}")
            continue
        try:
            actual = sha256_file(fpath)
        except (OSError, ValueError) as exc:
            issues.append(f"Archive inspect error {fname}: {exc}")
            continue
        if actual != digest:
            issues.append(
                f"Archive SHA-256 mismatch: release-assets/{fname} "
                f"(actual {actual[:16]} != SHA256SUMS {digest[:16]})"
            )
        else:
            verified += 1
        asc = ra / f"{fname}.asc"
        if asc.is_file():
            sig_pairs.append((asc, fpath))
        else:
            issues.append(f"Missing release signature: release-assets/{fname}.asc")

    return verified, sig_pairs


def verify_gpg_signatures(
    root: Path, sig_pairs: list[tuple[Path, Path]], issues: list[str]
) -> int:
    key_path = root / "KEYS" / "OSH-RELEASE-SIGNING-KEY.asc"
    if not key_path.is_file():
        issues.append("Missing KEYS/OSH-RELEASE-SIGNING-KEY.asc")
        return 0

    try:
        gpg = find_gpg()
    except FileNotFoundError as exc:
        issues.append(str(exc))
        return 0

    all_pairs = [
        (root / rel_dir / "MANIFEST.sha256.asc", root / rel_dir / "MANIFEST.sha256")
        for rel_dir, _ in MAIN_BINARIES
        if (root / rel_dir / "MANIFEST.sha256.asc").is_file()
        and (root / rel_dir / "MANIFEST.sha256").is_file()
    ] + sig_pairs

    verified = 0
    with tempfile.TemporaryDirectory(prefix="osh-gpg-") as gpghome:
        env = os.environ.copy()
        env["GNUPGHOME"] = gpghome
        try:
            os.chmod(gpghome, 0o700)
        except OSError:
            pass

        imp = subprocess.run(
            [gpg, "--batch", "--quiet", "--import", str(key_path)],
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if imp.returncode != 0:
            issues.append(f"GPG key import failed: {imp.stderr.strip()}")
            return 0

        for asc, target in all_pairs:
            res = subprocess.run(
                [gpg, "--batch", "--status-fd", "1", "--verify", str(asc), str(target)],
                env=env,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
            rel_asc = asc.relative_to(root).as_posix()
            if res.returncode != 0:
                issues.append(f"GPG verify failed: {rel_asc}: {res.stderr.strip()}")
                continue
            fpr_match = re.search(r"VALIDSIG\s+([0-9A-F]{40})", res.stdout)
            if not fpr_match or fpr_match.group(1) != EXPECTED_KEY_FPR:
                found = fpr_match.group(1) if fpr_match else "none"
                issues.append(
                    f"GPG signing key mismatch on {rel_asc}: got {found}, expected {EXPECTED_KEY_FPR}"
                )
                continue
            verified += 1

    return verified


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify OSH release manifests, docs, archives, and GPG signatures.")
    parser.add_argument("repo", nargs="?", default=".", help="Path to OSH repository root")
    parser.add_argument("--gpg", action="store_true", help="Verify detached .asc GPG signatures using isolated keyring")
    parser.add_argument("--skip-archives", action="store_true", help="Skip release-assets/ archive verification")
    args = parser.parse_args()

    root = Path(args.repo).resolve()
    issues: list[str] = []

    payload_ok, main_hashes = verify_bin_packages(root, issues)
    docs_ok = verify_docs_parity(root, main_hashes, issues)

    archives_ok = 0
    archive_sig_pairs: list[tuple[Path, Path]] = []
    if not args.skip_archives:
        archives_ok, archive_sig_pairs = verify_release_archives(root, issues)

    gpg_ok = 0
    if args.gpg:
        gpg_ok = verify_gpg_signatures(root, archive_sig_pairs, issues)

    print(
        f"Payload files matched: {payload_ok} | "
        f"Doc entries matched: {docs_ok}/{len(MAIN_BINARIES)} | "
        + (f"Archives matched: {archives_ok} | " if not args.skip_archives else "")
        + (f"GPG signatures verified: {gpg_ok} | " if args.gpg else "")
        + f"Issues: {len(issues)}"
    )
    if issues:
        for item in issues:
            print(f"  - {item}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
