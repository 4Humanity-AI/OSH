# Security Policy

## 1. Reporting a Vulnerability

If you discover a security issue in a distributed `OSH-Vault` or `OSH-WGS` package, documentation, or licensing workflow, please report it privately to:

- **Email:** [osh@4humanity.ai](mailto:osh@4humanity.ai)
- **Subject:** `OSH Security Report — [component and version]`

Please include the package name/version, binary SHA-256, reproduction steps on public or synthetic data, and any relevant redacted logs. Do **not** include patient data, private genomic reads, or valid `.lic` license keys in reports. We aim to acknowledge reports within 5 business days.

---

## 2. Verifying GPG Signatures & Release Integrity

Before running any binary:

1. Obtain packages only from **`https://github.com/4Humanity-AI/OSH`** or a direct channel confirmed by `osh@4humanity.ai`.
2. Import the release signing public key ([`KEYS/OSH-RELEASE-SIGNING-KEY.asc`](KEYS/OSH-RELEASE-SIGNING-KEY.asc)) and verify detached GPG signatures (key UID `OSH <osh@4humanity.ai>`, fingerprint `FA5C BC32 8A51 9DDD 91A8 399A 21A4 F7CD 790E 8686`):
   ```bash
   gpg --import KEYS/OSH-RELEASE-SIGNING-KEY.asc
   gpg --verify MANIFEST.sha256.asc MANIFEST.sha256
   gpg --verify SHA256SUMS.txt.asc SHA256SUMS.txt
   gpg --verify <archive>.asc <archive>
   ```
3. Compare the binary SHA-256 against [`BENCHMARKS.md`](BENCHMARKS.md) and run the package manifest check:
   - Linux: `sha256sum -c MANIFEST.sha256`
   - macOS: `shasum -a 256 -c MANIFEST.sha256`
   - Windows PowerShell: verify every entry with `Get-FileHash -Algorithm SHA256`

---

## 3. Permitted Passive Auditing Scope

Under [`LICENSE` Section 2(f)](LICENSE), evaluators and institutional security teams are expressly permitted to perform **passive operational auditing** without prior approval, including:

- Running inside isolated, read-only containers (`docker run --rm --network=none -v ...:ro`)
- Passive syscall & network observation (`strace -f -e trace=network`)
- File I/O monitoring and CPU/GPU/memory profiling

Note the distinction between `--network=none` (kernel blocks external egress) and `strace -f -e trace=network` (observes whether any network syscalls are attempted). Offline-issued licenses are verified to make zero network syscalls.

Active reverse engineering, decompilation, memory-dumping to extract secrets/weights, binary patching, or bypassing license/integrity controls remain prohibited under [`LICENSE` Section 3](LICENSE).

Distributed `OSH-Vault` and `OSH-WGS` runtimes enforce:

- **Dual-signed runtime integrity (`runtime.sig`)**: Fail-closed Ed25519 + ML-DSA-65 verification of the executable's slot-invariant BLAKE3 hash at startup.
- **Hardware-bound offline key sealing**: Host-bound offline licenses cryptographically couple key derivation and AEAD authentication to the live host fingerprint.
- **Thin launcher isolation (`OSH-Vault`)**: The core archival engine ships solely inside encrypted `assets/osh-vault-core.oshpak` and is unpacked ephemerally at runtime.
- **Active runtime watchdog**: A dedicated background thread continuously monitors for network/TLS sniffers, static-analysis tools, debuggers, and memory-dumping utilities during **both** compute/encode and decode/recovery runs, immediately halting and terminating child execution on detection while continuing to allow passive `strace -f -e trace=network` auditing.

---

## 4. License Key Hygiene

- **Never** commit `*.lic` files, `.osh_runtime/` state, or recovery tickets (`*.rec`) to Git repositories.
- **Never** bake a `.lic` file into a shared Docker/Singularity image layer; mount it read-only at runtime.
- Treat issued `.lic` files as non-transferable credentials scoped strictly to your approved organization and evaluation period.
