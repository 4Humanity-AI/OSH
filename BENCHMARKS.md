# Benchmarks & Reproducibility Specification

This document maps the distributed binaries in this repository to the historical measurements published on the **[4Humanity.ai OSH Performance Atlas](https://4humanity.ai/OSH/)** and outlines how independent evaluators can verify claims fairly and transparently.

> **Important:** Historical Atlas figures are project-reported results. **Do not combine metrics across different engine versions, reference-assisted vs reference-free modes, chromosome subsets, or CPU vs CUDA backends.**

---

## 1. Distributed Binary Inventory (This Release)

| Package Path | Binary | Version | Arch / Backend | Full SHA-256 |
| --- | --- | --- | --- | --- |
| `bin/osh-vault/windows-x86_64/` | `osh-vault.exe` | `v0.16.0` | Windows `x86_64` · CPU | `a69ce287b3402dad737362264c522c1a6c1d64598a2ab70abee7962fa74fc5ba` |
| `bin/osh-vault/linux-x86_64/` | `osh-vault` | `v0.16.0` | Linux `x86_64` · CPU (`glibc >= 2.34`) | `1792d15dfcd861a14cfacbf892f41fae92b7ca1fa9f41747ccdd24e0c6977233` |
| `bin/osh-vault/linux-aarch64/` | `osh-vault` | `v0.16.0` | Linux `aarch64` · CPU (`glibc >= 2.34`) | `93033a845bc93ce5dab4788f7aa853c86d22354e4f8c655dc9bee6db0e329565` |
| `bin/osh-vault/linux-aarch64-ascend910b/` | `osh-vault` | `v0.16.0` | Linux `aarch64` · **NPU + CPU** (Ascend 910B2 CANN 8.3+, `glibc >= 2.34`) | `1bd79792c9725d629b71727c56ca6391403e455c33f63d729786544b9389e12d` |
| `bin/osh-vault/macos-arm64/` | `osh-vault` | `v0.16.0` | macOS `arm64` (M1–M5) · CPU (ad-hoc signed) | `19f634fb241049052c12eca5cd70d9befa8b3fc7e0a15a80d78cad116cc5ccdd` |
| `bin/osh-wgs/linux-x86_64/` | `osh-wgs` | `v1.7.4` | Linux `x86_64` · CPU (`glibc >= 2.34`) | `7befe4a8f1f59323adb71aec3179165e7ac9ab7b44eae0b0d9558117fce82f78` |
| `bin/osh-wgs/linux-aarch64/` | `osh-wgs` | `v1.7.4` | Linux `aarch64` · CPU (`glibc >= 2.34`, static `musl` core) | `ef4b197e87646528511f0bfb21bd091562fb346e9efd70ee8e9b81cd6e11b051` |
| `bin/osh-wgs/macos-arm64/` | `osh-wgs` | `v1.7.4` | macOS `arm64` (M1–M5) · CPU (ad-hoc signed) | `c82e236e046bc94bec10be74b3affb583b111e1cec075b0dba2d04274a51355b` |

`OSH-WGS v1.7.4` bundles encrypted CPU builds of `osh-prism-call-v41` (default accuracy mode) and `osh-prism-call-v26` (`--mode fast`), plus `osh-prism-map`, `osh-pan`, `osh-vault`, `osh-vcfeval`, and `osh`.

---

## 2. Historical Atlas Reference Mapping

| Atlas Study | Published Engine | Mode / Conditions | Published Result | Notes for This Release |
| --- | --- | --- | --- | --- |
| [`#study-archive`](https://4humanity.ai/OSH/#study-archive) | `osh-vault v0.16.1` | HG002 10M, 4-Q, **reference-assisted** F0, `cool` | `6.017×` vs `fq.gz` (`16.62%`, `252.1 MB`) | Minor version newer than bundled `v0.16.0` |
| [`#study-archive`](https://4humanity.ai/OSH/#study-archive) | `osh-vault v0.16.1` | HG002 10M, 4-Q, **reference-assisted** F0, `warm` | `5.835×` (`260.0 MB`, decode `9.7 s`) | Minor version newer than bundled `v0.16.0` |
| [`#study-archive-bam`](https://4humanity.ai/OSH/#study-archive-bam) | `osh-vault v0.16.1` | GIAB HG001 chr21 41-Q BAM (`141.91 MB`), **reference-assisted** `ref_cool` (F2) | `60.53 MB` (`−19.3%` vs CRAM 3.1 `75.03 MB`) | Minor version newer than bundled `v0.16.0` |
| [`#study-archive-bam`](https://4humanity.ai/OSH/#study-archive-bam) | `osh-vault v0.16.1` | Same BAM, **reference-free** `noref_cool` (F2) | `74.98 MB` (`−0.1%` vs CRAM 3.1 `75.03 MB`) | Minor version newer than bundled `v0.16.0` |
| [`#study-vault-scale-wgs`](https://4humanity.ai/OSH/#study-vault-scale-wgs) | `osh-vault` | HG002 `15.44 GB` + SRR14724532 `7.67 GB`, **reference-free** `warm` F0 (`-t 16`) | Peak RSS `3,835 MB` (`3.84 GB`, `−87.0%` vs `29.55 GB`) | Directly testable on CPU |
| [`#study-wgs30x`](https://4humanity.ai/OSH/#study-wgs30x) | `OSH Prism Nexus v25` | NIST GIAB HG002 v4.2.1, 30× WGS, **Pure CPU** | `2,398.93 s`, SNV F1 `0.996038`, InDel F1 `0.993250` | Comparable CPU workload |
| [`#study-wgs30x`](https://4humanity.ai/OSH/#study-wgs30x) | `OSH Prism Nexus v26` | NIST GIAB HG002 v4.2.1, 30× WGS, **CUDA** (NVIDIA GB10) | `353.95 s`, SNV F1 `0.99603`, InDel F1 `0.99320` | CUDA backend **not** in this CPU release |
| [`#study-prism-v41-holdout`](https://4humanity.ai/OSH/#study-prism-v41-holdout) | `OSH Prism-PanGraph v41` | GIAB v4.2.1 **chr20–22 blind holdout (~162 Mb)** | SNV F1 `99.7543%`, InDel F1 `99.3478%` | Subset result (chr20–22 only) |

---

## 3. Independent Verification Protocol

### OSH-Vault (`v0.16.0`)

1. **Verify lossless restoration BEFORE reporting compression ratios.**
2. For `.fastq.gz` inputs, compare each restored FASTQ stream byte-for-byte against the **decompressed** original stream (headers, sequence, `+`, quality strings, record order, and line endings). Note that byte-exact restoration of decompressed FASTQ streams does **not** imply identical outer `gzip` container framing bytes.
3. Clearly distinguish:
   - **Reference-assisted (`--ref`)** vs **reference-free** modes
   - **Order-preserving (`F0`)** vs **reordered (`F1`, `--reorder`)** modes
   - **Lossless** vs **opt-in quality-binned (`--qbin`, `--lossy-q`)** modes
   - Ratio against raw FASTQ bytes vs `fq.gz` (`bgzip`) baseline bytes.

### OSH-WGS (`v1.7.4`)

1. Record the exact binary SHA-256, command flags, reference directory manifest, hardware specs, thread count, wall time boundaries, and peak RSS.
2. Score output VCFs independently of `osh-vcfeval` using standard external evaluators (e.g., `hap.py` / `rtg vcfeval`) against documented GIAB truth sets and high-confidence regions.
3. Report Precision, Recall, and F1 separately for SNVs and InDels, along with any failed runs, crashes, or resource errors. Results measured on a chromosome subset (e.g., chr20–22) apply strictly to that subset.

---

## 4. Publishing Your Findings

Under [`LICENSE` Section 2(e)](LICENSE), you are explicitly free to publish favorable, negative, or inconclusive results, discrepancies, and independently authored test scripts **without prior approval** from 4Humanity.ai. Please exclude `.lic` license files, private/patient data, and proprietary binary components from public posts.
