# Benchmarks & Reproducibility Specification

This document maps the distributed binaries in this repository to the historical measurements published on the **[4Humanity.ai OSH Performance Atlas](https://4humanity.ai/OSH/)** and outlines how independent evaluators can verify claims fairly and transparently.

> **Important:** Historical Atlas figures are project-reported results. **Do not combine metrics across different engine versions, reference-assisted vs reference-free modes, chromosome subsets, or CPU vs CUDA backends.**

---

## 1. Distributed Binary Inventory

### OSH-Vault v0.17.6 (GitHub Releases)

Published exclusively as signed release archives at **[GitHub Releases (`v0.17.6`)](https://github.com/4Humanity-AI/OSH/releases/tag/v0.17.6)** (not committed under `bin/`). *macOS `arm64` `v0.17.6` is deferred.*

| Release Archive | Size (bytes) | Archive SHA-256 | Runner Binary | Runner SHA-256 |
| --- | ---: | --- | --- | --- |
| `osh-vault-v0.17.6-windows-x86_64.zip` | `9,538,603` | `045079d64663e3773e9b4f7188c96d555392477285a9b8408d10bef81c90857e` | `osh-vault.exe` | `b262bb230dd0fe79c0eeeda2d9b3299fc931c34245c39a660ea66dff8cd065bf` |
| `osh-vault-v0.17.6-linux-x86_64.tar.gz` | `8,661,542` | `156bb35d07298009d2e4dd3137d913919f9cd03391a77e35697a34a4b20c0bfa` | `osh-vault` | `68846a9e022cca88c642e347a3409678b331e50cfa557fae75926397d24debef` |
| `osh-vault-v0.17.6-linux-aarch64.tar.gz` | `7,541,262` | `db05cc6f64c36d5886e657468071829126785b056cc89f9e2d014719c2ff263a` | `osh-vault` | `c9aeb0e468a47b9f3fd866250697ef7bae3e7fa0aae5f7167975a46a968ed8c1` |
| `osh-vault-v0.17.6-linux-aarch64-ascend910b.tar.gz` | `7,666,623` | `87d2ad89645540e9deff370e0bcafcd09247677e4c607169bb4c26c4de804984` | `osh-vault` | `c9aeb0e468a47b9f3fd866250697ef7bae3e7fa0aae5f7167975a46a968ed8c1` |

The `linux-aarch64-ascend910b` archive additionally includes the encrypted Ascend 910B2 coprocessor module `assets/osh-neuroq-v4-npu.oshpak` (`125,124` bytes, SHA-256 `5d69a52f7cc9e6909075e0fe56952739647441a4c261607fe94c393e5a74463d`).

### Previous Inventory Retained in `bin/` (`OSH-Vault v0.16.0` & `OSH-WGS v1.7.4`)

| Package Path | Binary | Version | Arch / Backend | Full SHA-256 |
| --- | --- | --- | --- | --- |
| `bin/osh-vault/windows-x86_64/` | `osh-vault.exe` | `v0.16.0` | Windows `x86_64` · CPU | `f171a2579f4cd7dbfdc0fa5dfe0808a74dfa941dbbd7aea0a9fe7164b7626d26` |
| `bin/osh-vault/linux-x86_64/` | `osh-vault` | `v0.16.0` | Linux `x86_64` · CPU (`glibc >= 2.34`) | `7bbb40d0dc55c14e9057638354cb350d1244081abc604d3073d6ed0a19912636` |
| `bin/osh-vault/linux-aarch64/` | `osh-vault` | `v0.16.0` | Linux `aarch64` · CPU (`glibc >= 2.34`) | `4c353d628ef43f4b1314fab13c7a25d41f6fd8d9a32e458820201ccae496d5ae` |
| `bin/osh-vault/linux-aarch64-ascend910b/` | `osh-vault` | `v0.16.0` | Linux `aarch64` · **NPU + CPU** (Ascend 910B2 CANN 8.3+, `glibc >= 2.34`) | `4c353d628ef43f4b1314fab13c7a25d41f6fd8d9a32e458820201ccae496d5ae` |
| `bin/osh-vault/macos-arm64/` | `osh-vault` | `v0.16.0` | macOS `arm64` (M1–M5) · CPU (ad-hoc signed) | `e9ef231476d7fda0f90e01b406d11b4c6289b28125e129c4f94c78748f0b03be` |
| `bin/osh-wgs/linux-x86_64/` | `osh-wgs` | `v1.7.4` | Linux `x86_64` · CPU (`glibc >= 2.34`) | `d318794289f7b40d3e14e2ef63ec98dd69c945e9baa04c1c887fc522d5e88f07` |
| `bin/osh-wgs/linux-aarch64/` | `osh-wgs` | `v1.7.4` | Linux `aarch64` · CPU (`glibc >= 2.34`, static `musl` core) | `2db42f44d3954fb5ed74f7283464dc49de9d03e03247af9d1b27837bf30af0e8` |
| `bin/osh-wgs/macos-arm64/` | `osh-wgs` | `v1.7.4` | macOS `arm64` (M1–M5) · CPU (ad-hoc signed) | `ed2201870a5b7e20c5be6c8a1071316ab6496cdc611dcc2483e09148479f3248` |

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
