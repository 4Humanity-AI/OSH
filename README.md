<p align="center">
  <a href="https://4humanity.ai/OSH/">
    <img alt="4Humanity.ai OSH — Open Science for Humanity" src="assets/4humanity-osh-banner.svg" width="100%">
  </a>
</p>

<p align="center">
  <a href="https://github.com/4Humanity-AI/OSH/stargazers"><img alt="GitHub Stars" src="https://img.shields.io/github/stars/4Humanity-AI/OSH?style=flat-square&logo=github&label=Stars"></a>
  <a href="https://github.com/4Humanity-AI/OSH/network/members"><img alt="GitHub Forks" src="https://img.shields.io/github/forks/4Humanity-AI/OSH?style=flat-square&logo=github&label=Forks"></a>
  <a href="https://github.com/4Humanity-AI/OSH/releases/latest"><img alt="Latest Release" src="https://img.shields.io/github/v/release/4Humanity-AI/OSH?style=flat-square&label=Release&color=0969da"></a>
  <a href="https://github.com/4Humanity-AI/OSH/releases"><img alt="Total Downloads" src="https://img.shields.io/github/downloads/4Humanity-AI/OSH/total?style=flat-square&label=Downloads&color=1a7f37"></a>
  <img alt="Platforms" src="https://img.shields.io/badge/Platforms-Windows%20%C2%B7%20Linux%20x86__64%20%C2%B7%20ARM64%20%C2%B7%20macOS%20M--Series-444?style=flat-square">
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/License-Proprietary%20%C2%B7%20Research%20Evaluation-0f766e?style=flat-square"></a>
  <a href="https://4humanity.ai/OSH/"><img alt="Performance Atlas" src="https://img.shields.io/badge/Atlas-4humanity.ai%2FOSH-0a7ea4?style=flat-square"></a>
</p>

<p align="center">
  <a href="https://4humanity.ai/OSH/"><strong>Performance Atlas</strong></a> ·
  <a href="BENCHMARKS.md"><strong>Benchmarks</strong></a> ·
  <a href="#packages--reproducibility-matrix"><strong>Packages</strong></a> ·
  <a href="#request-a-license"><strong>Request a License</strong></a> ·
  <a href="PRIVACY.md"><strong>Privacy</strong></a> ·
  <a href="SECURITY.md"><strong>Security</strong></a> ·
  <a href="LICENSE"><strong>License</strong></a> ·
  <a href="THIRD_PARTY_NOTICES.md"><strong>Third-Party Notices</strong></a>
</p>

---

## Independent Evaluation Release

The **OSH Omics Suite** provides prebuilt computational engines for whole-genome sequencing analysis (**`OSH-WGS v1.7.4`**) and lossless genomic data archiving (**`OSH-Vault v0.17.6`** latest via GitHub Releases; `v0.16.0` retained in `bin/`). Researchers and engineers are invited to independently evaluate our published claims on their own infrastructure.

**Offline & direct HTTPS activation · Controlled licensing · Independent benchmarking**  
Free evaluation, academic, and student licenses are available upon approval from **[osh@4humanity.ai](mailto:osh@4humanity.ai)**. Core engines are proprietary (source code is not released). **Research and evaluation use only — clinical and diagnostic use is excluded.**

> **Our Commitment to Independent Verification**  
> You are welcome to test our software, challenge our claims, publish your findings (including negative or inconclusive results), and report where we fall short. We believe scientific credibility is earned through independent scrutiny. See [`LICENSE` Section 2(e)–(f)](LICENSE).

### Brand Hierarchy

| Name | Role |
| --- | --- |
| **4Humanity.ai** | Research initiative and parent brand |
| **OSH — Open Science for Humanity** | Open scientific evaluation & benchmarking infrastructure ([https://4humanity.ai/OSH/](https://4humanity.ai/OSH/)) |
| **OSH Omics Suite** | Proprietary multi-omics binary software suite |
| **OSH-WGS** | Whole-genome alignment, calling & evaluation engine (`v1.7.4`) |
| **OSH-Vault** | Lossless & controllable genomic/general archival engine (`v0.17.6` via GitHub Releases; `v0.16.0` in `bin/`) |

---

## Packages & Reproducibility Matrix

No source code and no `.lic` license keys are included in this repository. Each package ships a `MANIFEST.sha256` checksum manifest and detached GPG signature (`.asc`); verify hashes and signatures before running.

### OSH-Vault v0.17.6 (Latest — GitHub Releases)

Starting with **`v0.17.6`**, new `OSH-Vault` binary packages are published exclusively via **[GitHub Releases (`v0.17.6`)](https://github.com/4Humanity-AI/OSH/releases/tag/v0.17.6)** (not committed into `bin/`). *macOS `arm64` `v0.17.6` is deferred and not included in this release.*

| Release Archive | Version | Platform / Arch | Backend | Runner SHA-256 (first 16 hex) | Archive SHA-256 (first 16 hex) |
| --- | --- | --- | --- | --- | --- |
| `osh-vault-v0.17.6-windows-x86_64.zip` | `v0.17.6` | Windows `x86_64` | CPU | `b262bb230dd0fe79` | `045079d64663e377` |
| `osh-vault-v0.17.6-linux-x86_64.tar.gz` | `v0.17.6` | Linux `x86_64` (`glibc >= 2.34`) | CPU | `68846a9e022cca88` | `156bb35d07298009` |
| `osh-vault-v0.17.6-linux-aarch64.tar.gz` | `v0.17.6` | Linux `aarch64` (`arm64`) | CPU | `c9aeb0e468a47b9f` | `db05cc6f64c36d58` |
| `osh-vault-v0.17.6-linux-aarch64-ascend910b.tar.gz` | `v0.17.6` | Linux `aarch64` (`glibc >= 2.34`) | **NPU + CPU** (Ascend 910B2) | `c9aeb0e468a47b9f` | `87d2ad89645540e9` |

*\*`linux-aarch64` and `linux-aarch64-ascend910b` share the identical hardened thin launcher (`c9aeb0e468a47b9f`); the `ascend910b` archive additionally bundles the encrypted Ascend 910B2 coprocessor `assets/osh-neuroq-v4-npu.oshpak` (`5d69a52f7cc9e690`). Full 64-hex hashes are listed in [`BENCHMARKS.md`](BENCHMARKS.md) and `SHA256SUMS.txt` on the release page.*

### Previous Packages Retained in `bin/` (`OSH-Vault v0.16.0` & `OSH-WGS v1.7.4`)

| Distribution | Version | Platform / Arch | Backend | Binary SHA-256 (first 16 hex) | Reproducible with This Release |
| --- | --- | --- | --- | --- | --- |
| [`bin/osh-vault/windows-x86_64/`](bin/osh-vault/windows-x86_64/) | `v0.16.0` | Windows `x86_64` | CPU | `f171a2579f4cd7db` | `OSH-Vault v0.16.0` lossless FASTQ/BAM/generic archiving & roundtrip verification |
| [`bin/osh-vault/linux-x86_64/`](bin/osh-vault/linux-x86_64/) | `v0.16.0` | Linux `x86_64` (`glibc >= 2.34`) | CPU | `7bbb40d0dc55c14e` | `OSH-Vault v0.16.0` lossless FASTQ/BAM/generic archiving & offline container runs |
| [`bin/osh-vault/linux-aarch64/`](bin/osh-vault/linux-aarch64/) | `v0.16.0` | Linux `aarch64` (`arm64`) | CPU | `4c353d628ef43f4b` | `OSH-Vault v0.16.0` lossless FASTQ/BAM/generic archiving & offline container runs |
| [`bin/osh-vault/linux-aarch64-ascend910b/`](bin/osh-vault/linux-aarch64-ascend910b/) | `v0.16.0` | Linux `aarch64` (`glibc >= 2.34`) | **NPU + CPU** (Ascend 910B2) | `4c353d628ef43f4b` | `OSH-Vault v0.16.0` CPU + encrypted Ascend 910B2 CANN/NEON neural coprocessor (`neuro-npu`) |
| [`bin/osh-vault/macos-arm64/`](bin/osh-vault/macos-arm64/) | `v0.16.0` | macOS `arm64` (M1–M5) | CPU | `e9ef231476d7fda0` | `OSH-Vault v0.16.0` lossless FASTQ/BAM/generic archiving on Apple Silicon |
| [`bin/osh-wgs/linux-x86_64/`](bin/osh-wgs/linux-x86_64/) | `v1.7.4` | Linux `x86_64` (`glibc >= 2.34`)* | CPU | `d318794289f7b40d` | `OSH-WGS v1.7.4` CPU pipeline (bundles `v41` default & `v26` fast CPU callers) |
| [`bin/osh-wgs/linux-aarch64/`](bin/osh-wgs/linux-aarch64/) | `v1.7.4` | Linux `aarch64` (`arm64`, static `musl` core) | CPU | `2db42f44d3954fb5` | `OSH-WGS v1.7.4` CPU pipeline (bundles `v41` default & `v26` fast CPU callers) |
| [`bin/osh-wgs/macos-arm64/`](bin/osh-wgs/macos-arm64/) | `v1.7.4` | macOS `arm64` (M1–M5) | CPU | `ed2201870a5b7e20` | `OSH-WGS v1.7.4` CPU pipeline on Apple Silicon (bundles `v41` default & `v26` fast CPU callers; requires Homebrew `samtools`) |
| Separate GPU package (planned) | Roadmap | Linux `x86_64` / `aarch64` (NVIDIA GB10+) | CUDA | — | Outside this CPU release (needed for CUDA `353.95 s` benchmark) |
| Separate GPU package (roadmap) | Roadmap | macOS `arm64` (Apple Silicon M-Series) | Metal | — | Roadmap (outside this CPU release) |

*\*`bin/osh-vault/linux-aarch64/` and `bin/osh-vault/linux-aarch64-ascend910b/` share the identical hardened thin launcher (`4c353d628ef43f4b`); the `ascend910b` package additionally bundles the encrypted Ascend 910B2 coprocessor `assets/osh-neuroq-v4-npu.oshpak` (`9dfd4eac773892e5`).*  

*\*Windows users can run `OSH-WGS v1.7.4` (`linux-x86_64`) via WSL2. Full SHA-256 hashes are recorded in [`BENCHMARKS.md`](BENCHMARKS.md) and each package's `MANIFEST.sha256`.*  
*The GRCh38 reference directory (`ref/`, ~20.2 GB) is not bundled; mount via `ln -s /path/to/ref ./ref` or `--ref-dir /path/to/ref`. Third-party licenses (`SAMtools` / `HTSlib`, including the Modified 3-Clause BSD notice for `cram/`) are shipped in [`third_party_licenses/`](third_party_licenses/) and inside each `OSH-WGS` Linux package — see [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).*

---

## Published Atlas Benchmarks (Historical Reference)

The table below mirrors **exact published measurements** from the 54-study **[4Humanity.ai OSH Performance Atlas](https://4humanity.ai/OSH/)**. These are project-reported historical runs; **do not combine results across engine versions, modes, reference-assisted vs reference-free settings, or CPU vs CUDA backends.** See **[`BENCHMARKS.md`](BENCHMARKS.md)** for full verification guidelines.

| Engine / Study | Dataset & Mode | Backend | Reported Result | Included in This Release? |
| --- | --- | --- | --- | --- |
| [`OSH-Vault v0.16.1`](https://4humanity.ai/OSH/#study-archive) | HG002 10M, 4-Q, **reference-assisted** F0, `cool` | CPU | **6.017×** vs `fq.gz` (`16.62%`, `252.1 MB`) | Newer minor (`v0.16.0` shipped here) |
| [`OSH-Vault v0.16.1`](https://4humanity.ai/OSH/#study-archive) | Same HG002 10M, **reference-assisted** F0, `warm` | CPU | **5.835×** (`260.0 MB`, decode `9.7 s`) | Newer minor (`v0.16.0` shipped here) |
| [`OSH-Vault v0.16.1`](https://4humanity.ai/OSH/#study-archive-bam) | GIAB HG001 chr21 41-Q BAM, **reference-assisted** `ref_cool` (F2) | CPU | **60.53 MB** (`−19.3%` vs CRAM 3.1 `75.03 MB`) | Newer minor (`v0.16.0` shipped here) |
| [`OSH-Vault v0.16.1`](https://4humanity.ai/OSH/#study-archive-bam) | Same BAM, **reference-free** `noref_cool` (F2) | CPU | **74.98 MB** (`−0.1%` vs CRAM 3.1 `75.03 MB`) | Newer minor (`v0.16.0` shipped here) |
| [`OSH-Vault` multi-GB](https://4humanity.ai/OSH/#study-vault-scale-wgs) | HG002 `15.44 GB` + SRR14724532 `7.67 GB`, `warm` F0 (`-t 16`) | CPU | **3.84 GB** peak RSS (`3,835 MB`, −87.0% vs `29.55 GB`) | Re-testable on `v0.16.0` |
| [`OSH Prism Nexus v25`](https://4humanity.ai/OSH/#study-wgs30x) | NIST GIAB HG002 v4.2.1, 30× WGS | **Pure CPU** | **2,398.93 s**, SNV F1 `0.996038`, InDel F1 `0.993250` | Comparable CPU mode |
| [`OSH Prism Nexus v26`](https://4humanity.ai/OSH/#study-wgs30x) | NIST GIAB HG002 v4.2.1, 30× WGS (NVIDIA GB10) | **CUDA** | **353.95 s**, SNV F1 `0.99603`, InDel F1 `0.99320` | Outside this CPU release |
| [`OSH Prism-PanGraph v41`](https://4humanity.ai/OSH/#study-prism-v41-holdout) | GIAB v4.2.1 **chr20–22 blind holdout (~162 Mb)** | CPU / PanGraph | SNV F1 **99.7543%**, InDel F1 **99.3478%** | `v41` weights bundled (chr20–22 subset only) |

> **Permanent Archive Recovery (`OSH-Vault v0.16.0`):** With a valid signed `osh-vault.lic` (even after expiry or run-quota exhaustion), `decompress`, `stats`, and `scrub` remain **permanently available with zero quota consumed** ([`LICENSE` Section 2(g)](LICENSE)). New archiving (`compress`, `transcode`, `index-ref`, `query`) requires an active license. Always keep independent backups for critical datasets.

---

## Request a License

No `.lic` license keys are distributed in this repository. Before running a machine-fingerprint command, please review **[`PRIVACY.md`](PRIVACY.md)** explaining what local fields are hashed, what is sent by email, retention duration, and deletion requests.

1. **Download or clone** your target package and verify `MANIFEST.sha256` (no license required).
2. **Generate your one-way 64-hex hardware fingerprint** (no license required, consumes no quota):
   - Windows (`OSH-Vault`): `.\osh-vault.exe license-hwfp`
   - Linux / macOS (`OSH-Vault`): `./osh-vault license-hwfp`
   - Linux / macOS (`OSH-WGS`): `./osh-wgs hwfp`
3. **Email [`osh@4humanity.ai`](mailto:osh@4humanity.ai)** using the template below:
   ```text
   Subject: OSH License Request — [Academic / Student / Independent Evaluation / Commercial]

   Full Name:
   Organization / University (and Department/Lab):
   Institutional Email:
   License Tier Requested: [Academic Research / Student / Independent Evaluation / Commercial]
   Target Package & Platform: [OSH-Vault v0.16.0 | OSH-WGS v1.7.4] × [Windows x86_64 | Linux x86_64 | Linux aarch64 | macOS arm64]
   Environment: [Workstation / Container / Shared Cluster]
   Intended Non-Clinical Use (public benchmark ID or synthetic test description):
   Hardware Fingerprint (64-hex digest only — do NOT attach raw hardware logs):
   ```
   *Do **not** email patient data, private sequences, raw hardware inventories, or `.lic` files.*
4. **Install the issued key** (`osh-vault.lic` / `osh-wgs.lic`):
   - **Linux / macOS (`OSH-Vault`):** save to `license/osh-vault.lic` (or export `OSH_VAULT_LICENSE=/path/to/osh-vault.lic`).
   - **Windows (`OSH-Vault`):** because the package root already contains `LICENSE` and NTFS is case-insensitive, store `osh-vault.lic` outside the package root (e.g. `$env:USERPROFILE\.osh\osh-vault.lic`) and set `$env:OSH_VAULT_LICENSE` or pass `--license <path>`.
   - **`OSH-WGS`:** save to `license/osh-wgs.lic`.
5. **Activate with your registered applicant email (`OSH-Vault v0.17.6+`, 0 quota consumed):**
   - Supports offline (`SignedOffline`), direct HTTPS (`OnlineCloud` / `Hybrid`, end-to-end encrypted), and hardware-key (`HardwareDongle`) modes as issued in your `.lic`.
   - Linux: `./osh-vault activate --email you@institution.edu`
   - Windows: `.\osh-vault.exe activate --email you@institution.edu`
6. **Verify status** (does not consume quota): `license-status` (`OSH-Vault`) or `status` (`OSH-WGS`).

### Licensing Tiers

| Tier | Eligibility & Scope | Terms |
| --- | --- | --- |
| **Academic Research** | Degree-granting universities & registered non-profit labs (non-commercial data only) | Free upon approval |
| **Student** | Currently enrolled degree students (personal educational & thesis use) | Free upon approval |
| **Independent Evaluation** | Internal non-production benchmarking (for-profit entities may apply; public/synthetic data) | Free upon approval |
| **Commercial / Enterprise** | Production deployment, Commercial Data, or paid internal/external workflows | Separate agreement (`osh@4humanity.ai`) |
| **OEM / Integration** | Embedding, bundling, or managed SaaS/API distribution | Separate agreement (`osh@4humanity.ai`) |
| **Clinical / Diagnostic Use** | Medical diagnosis, treatment decisions, or clinical reporting | **Not authorized under this release** |

---

## Offline Verification & Container Usage

Both Linux releases (`x86_64` and `aarch64`, built with `glibc <= 2.34`) support read-only mounts (`:ro`), small `/dev/shm` containers, and passive `strace -f -e trace=network` syscall auditing (explicitly permitted by [`LICENSE` Section 2(f)](LICENSE)):

```bash
# Example: offline, read-only package/data/ref mounts with separate writable output & runtime dirs
docker run --rm --network=none \
  -v /path/to/osh-vault/linux-aarch64:/opt/osh:ro \
  -v /path/to/input:/data:ro \
  -v /path/to/output:/out \
  -e OSH_RUNTIME_DIR=/tmp/osh_rt \
  ubuntu:22.04 /opt/osh/osh-vault compress -i /data/reads.fq.gz -o /out/reads.oshv --profile cool -t 8
```

Note the distinction between `--network=none` container isolation (blocks external egress) and `strace -f -e trace=network` (records whether any network syscalls are attempted at all). See [`SECURITY.md`](SECURITY.md) for verification details.

---

## Quick Start

### OSH-Vault (`v0.17.6` via GitHub Releases / `v0.16.0` in `bin/`) — Full guide: [`docs/OSH-Vault.md`](docs/OSH-Vault.md)

```bash
# After extracting osh-vault-v0.17.6-<platform> (or inside bin/osh-vault/<platform>)
chmod +x osh-vault && sha256sum -c MANIFEST.sha256
gpg --verify MANIFEST.sha256.asc MANIFEST.sha256

# Activate once with your registered email (v0.17.6+, 0 quota consumed)
./osh-vault activate --email you@institution.edu
./osh-vault license-status
./osh-vault advise     -i reads_R1.fq.gz -I reads_R2.fq.gz --json
./osh-vault compress   -i reads_R1.fq.gz -I reads_R2.fq.gz -o sample.oshv --profile cool -t 8 --json
./osh-vault decompress -i sample.oshv -o out_R1.fq -O out_R2.fq -t 8
./osh-vault stats      -i sample.oshv --json
```

### OSH-WGS (`v1.7.4`) — Full guide: [`docs/OSH-WGS.md`](docs/OSH-WGS.md)

```bash
cd bin/osh-wgs/linux-x86_64     # or linux-aarch64
chmod +x osh-wgs bin_pub/samtools lib/samtools.bin
sha256sum -c MANIFEST.sha256
ln -s /path/to/ref ./ref

./osh-wgs status
./osh-wgs run --mode wgs -1 sample_R1.fq.gz -2 sample_R2.fq.gz -o out/
./osh-wgs eval --help
./osh-wgs tool osh-vault -- --help
```

---

## Documentation

- [`BENCHMARKS.md`](BENCHMARKS.md) — Exact binary SHA-256 table, Atlas mapping, and independent scoring methodology
- [`PRIVACY.md`](PRIVACY.md) — Hardware fingerprint inputs, email handling, retention, and deletion policy
- [`SECURITY.md`](SECURITY.md) — Vulnerability disclosure, integrity checks, and permitted passive auditing
- [`CHANGELOG.md`](CHANGELOG.md) — Release history, platform support, and known limitations
- [`docs/OSH-Vault.md`](docs/OSH-Vault.md) · [`docs/OSH-WGS.md`](docs/OSH-WGS.md) — Full CLI guides
- [`LICENSE`](LICENSE) · [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) — Licensing & complete upstream notices
- [`KEYS/OSH-RELEASE-SIGNING-KEY.asc`](KEYS/OSH-RELEASE-SIGNING-KEY.asc) — Release signing GPG public key (`FA5C BC32 8A51 9DDD 91A8 399A 21A4 F7CD 790E 8686`)
- [`https://4humanity.ai/OSH/`](https://4humanity.ai/OSH/) — Interactive Multi-Omics Performance Atlas

---

## Verifying GPG Release Signatures

All `MANIFEST.sha256` files, release archives, and `SHA256SUMS.txt` are signed with the release GPG key:

- **UID:** `OSH <osh@4humanity.ai>`
- **Fingerprint:** `FA5C BC32 8A51 9DDD 91A8 399A 21A4 F7CD 790E 8686`
- **Public key:** [`KEYS/OSH-RELEASE-SIGNING-KEY.asc`](KEYS/OSH-RELEASE-SIGNING-KEY.asc)

```bash
gpg --import KEYS/OSH-RELEASE-SIGNING-KEY.asc
gpg --verify MANIFEST.sha256.asc MANIFEST.sha256
gpg --verify SHA256SUMS.txt.asc SHA256SUMS.txt
gpg --verify OSH-Vault-v0.16.0-linux-x86_64.tar.gz.asc OSH-Vault-v0.16.0-linux-x86_64.tar.gz
```

---

## Star History

If OSH is useful in your research or benchmarking, consider starring the repository to support independent evaluation and transparent reporting.

[![Star History Chart](https://api.star-history.com/svg?repos=4Humanity-AI/OSH&type=Date)](https://star-history.com/#4Humanity-AI/OSH&Date)

---

## Contact

- **Licensing, evaluation requests, privacy deletions, and security reports**: [osh@4humanity.ai](mailto:osh@4humanity.ai)
- **Performance Atlas**: [https://4humanity.ai/OSH/](https://4humanity.ai/OSH/)

---

**WARRANTY DISCLAIMER:** THIS SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE, AND NON-INFRINGEMENT. IN NO EVENT SHALL 4HUMANITY.AI, THE AUTHORS, OR COPYRIGHT HOLDERS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES ARISING IN ANY WAY OUT OF THE USE OF OR INABILITY TO USE THIS SOFTWARE. SEE [LICENSE](LICENSE) FOR FULL TERMS.
