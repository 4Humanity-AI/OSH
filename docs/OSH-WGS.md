# OSH-WGS v1.7.4 User Guide

`osh-wgs` is the protected binary distribution of **4Humanity.ai OSH (Open Science for Humanity) — OSH-WGS v1.7.4**, providing end-to-end whole-genome sequencing processing, variant-calling evaluation, and integrated `OSH-Vault` archiving.

> **Proprietary Evaluation Software — Research Use Only.** Commercial and clinical/diagnostic uses are excluded. Independent benchmarking & publication of findings (including negative results) are explicitly permitted under [LICENSE §2(e)](../LICENSE).  
> **License required:** Review [PRIVACY.md](../PRIVACY.md), then email **`osh@4humanity.ai`** to obtain `license/osh-wgs.lic`. See [BENCHMARKS.md](../BENCHMARKS.md) for binary SHA-256s and Atlas version alignment.

---

## 1. Platform & Accelerator Matrix

| Package Directory | Platform / Arch | Backend | Status & Notes |
| --- | --- | --- | --- |
| `bin/osh-wgs/linux-x86_64/` | Linux `x86_64` (`amd64`)* | CPU | Available (`glibc >= 2.34`: Ubuntu 22.04/24.04, Debian 12, CentOS Stream 9, Rocky 9, Alma 9, openEuler 22.03+) |
| `bin/osh-wgs/linux-aarch64/` | Linux `aarch64` (`arm64`) | CPU | Available (7 core encrypted engines statically linked with `musl`; `osh-wgs` and `samtools` link system `glibc`) |
| `bin/osh-wgs/macos-arm64/` | macOS `arm64` (Apple Silicon M1–M5) | CPU | Available (ad-hoc signed; install `samtools` via Homebrew for BAM/CRAM) |
| Separate GPU package (planned) | Linux `x86_64` / `aarch64` (NVIDIA GB10+) | CUDA | Planned |
| Separate GPU package (roadmap) | macOS `arm64` (Apple Silicon M-Series) | Metal | Roadmap |

*\*Windows users can run the `linux-x86_64` package under WSL2.*

The GRCh38 reference genome directory (`ref/`, ~20.2 GB) is not bundled. Mount an existing reference via `ln -s /path/to/ref ./ref` or `--ref-dir`.

---

## 2. Package Layout & Verification

```text
<platform>/
├── osh-wgs                        # Protected runner entrypoint
├── license/
│   └── PLACE_LICENSE_HERE.txt     # Save your issued osh-wgs.lic here
├── vault/
│   ├── runtime.sig                # Dual-signed (Ed25519 + ML-DSA-65) runner integrity manifest
│   ├── bin/*.oshpak               # Encrypted bioinformatics engines
│   ├── models/weights_v26/*.oshpak# Encrypted v26 model weights
│   ├── models/weights_v41/*.oshpak# Encrypted v41 model weights
│   └── scripts/*.oshpak           # Encrypted pipeline orchestration scripts
├── bin_pub/samtools               # Public SAMtools wrapper (see THIRD_PARTY_NOTICES.md)
├── lib/                           # Bundled runtime libs (where applicable)
├── models/grc-exclusions.hg38.bed # Public GRCh38 exclusion regions
├── MANIFEST.sha256                # SHA-256 checksums for all package files
└── README.md                      # Quick reference
```

Set executable permissions and verify integrity:

```bash
chmod +x osh-wgs bin_pub/samtools
[ -f lib/samtools.bin ] && chmod +x lib/samtools.bin
sha256sum -c MANIFEST.sha256    # or: shasum -a 256 -c MANIFEST.sha256 on macOS
ln -s /path/to/ref ./ref
```

---

## 3. Container & Offline Blind-Test Support

- **Read-only (`:ro`) package mounts**: Set `OSH_RUNTIME_DIR=/tmp/osh_rt` (otherwise `osh-wgs` automatically falls back to `$XDG_STATE_HOME/osh_runtime`, `$HOME/.local/state/osh_runtime`, or `/tmp/osh_runtime`).
- **Small `/dev/shm` handling**: `osh-wgs` checks available space on `/dev/shm` (>= 128 MiB) before using it; override with `OSH_TMPDIR=/path/to/fast-tmp`.
- **Restricted container environments**: `osh-wgs tool` automatically falls back to ephemeral temporary execution cleaned upon exit.
- **Air-gapped reproducibility**: Offline licenses perform zero network calls and support `strace -f -e trace=network` auditing on Linux.

---

## 4. License Activation & Usage

1. Export your hardware fingerprint (works without a license):
   ```bash
   ./osh-wgs hwfp
   ```
2. Email **`osh@4humanity.ai`** with your name, affiliation, intended non-commercial/academic/evaluation use, target package & platform, and the 64-character fingerprint.
3. Save the issued license file to `license/osh-wgs.lic`.
4. Verify activation (no quota used): `./osh-wgs status`.

Supported input modes (all 5): standard PE `FASTQ.gz`, variable-length/trimmed PE `FASTQ.gz`, single-end `FASTQ`/`FASTQ.gz`, aligned `BAM`, and aligned `CRAM`.

```bash
./osh-wgs run --mode wgs -1 sample_R1.fq.gz -2 sample_R2.fq.gz -o out/
./osh-wgs eval --help
./osh-wgs tool osh-vault -- --help
./osh-wgs tool osh-prism-map -- --help
```

---

## 5. Authorization Limits, Renewal & Recovery

Issued licenses may enforce maximum run count, UTC expiration date, cumulative execution duration, and/or cumulative input data volume.

- **Renewal**: Overwrite `license/osh-wgs.lic` with a newly issued key from `osh@4humanity.ai` (do not delete `.osh_runtime/`).
- **Online-managed licenses & endpoint migration**: Updated server-side limits sync automatically on the next verification check. To migrate to a new authorization server or configure failover endpoints, either install a newly issued `license/osh-wgs.lic` (comma-separated URLs supported) or override the runtime endpoint via `--authority-url <url[,url2]>` / `OSH_AUTHORITY_URL`.
- **Recovery from `LOCKED` state**: Email the tombstone file inside `.osh_runtime/` (or `$OSH_RUNTIME_DIR`) and `./osh-wgs hwfp` output to `osh@4humanity.ai` for a signed recovery ticket (`.rec`), then run:
  ```bash
  ./osh-wgs recover --ticket ./repair.rec
  ```
