# Changelog

All notable updates to the **4Humanity.ai OSH Omics Suite** binary distribution repository are recorded here.

---

## 2026-12 — Hardened Runtime Replacement (All 8 Packages: Windows, Linux `x86_64`/`aarch64`, Ascend 910B2, `macOS arm64`)

- **Thin launcher + encrypted core engine (`OSH-Vault v0.16.0`):** Split `osh-vault` into a compact thin launcher (`1.67 MB` Windows / `2.67 MB` `macOS arm64` / `2.95 MB` Linux `aarch64` / `3.49 MB` Linux `x86_64`) plus an encrypted native core engine (`assets/osh-vault-core.oshpak`), removing all plaintext archival engine code from the launcher binary.
- **Dual-signed runtime integrity manifests (`runtime.sig`):** Added fail-closed Ed25519 + ML-DSA-65 signed `assets/runtime.sig` (`OSH-Vault`) and `vault/runtime.sig` (`OSH-WGS`) verified against the slot-invariant executable BLAKE3 hash (any 1-byte patch outside the 64-byte seal slot triggers `BinaryPatchDetected` self-sealing).
- **Hardware-bound offline key sealing:** Offline license key unwrapping is now cryptographically bound to the live host hardware fingerprint hash (`HWFP`) in key derivation and AEAD AAD.
- **Continuous runtime security watchdog:** Added a dedicated background watchdog thread monitoring sniffers, static-analysis tools, debuggers, and memory dumpers during **both** encode/compute and decode/permanent-recovery execution, immediately terminating child processes on detection while preserving passive `strace -f -e trace=network` auditing (`LICENSE §2(f)`) and permanent post-expiry recovery (`LICENSE §2(g)`).
- **All 8 release packages updated:** `OSH-Vault v0.16.0` (`windows-x86_64`, `linux-x86_64`, `linux-aarch64`, `linux-aarch64-ascend910b`, `macos-arm64`) and `OSH-WGS v1.7.4` (`linux-x86_64`, `linux-aarch64`, `macos-arm64` — `osh-wgs` `2.99 MB`).

---

## 2026-12 — Initial Public Evaluation Release

### Distributed Packages

- **`OSH-Vault v0.16.0`** (`Windows x86_64`, `Linux x86_64`, `Linux aarch64`, `Linux aarch64 Ascend 910B2 NPU+CPU`, `macOS arm64` Apple Silicon M1–M5)
  - Unified `v0.16.0` package and CLI identity with `4Humanity.ai` branding (`https://4humanity.ai/OSH/`, `osh@4humanity.ai`).
  - Added encrypted Ascend 910B2 CANN + ARM NEON neural quality coprocessor package (`bin/osh-vault/linux-aarch64-ascend910b/`) via `osh-vault neuro-npu <selftest|encode|decode>`.
  - Supports read-only container mounts (`:ro`) via `OSH_RUNTIME_DIR` with automatic writable fallback.
  - Supports passive `strace -f -e trace=network` syscall auditing during offline evaluation.
  - **Permanent archive recovery:** `decompress`, `stats`, and `scrub` remain permanently permitted with zero quota consumed using a valid signed `.lic`, even after expiration or run-quota exhaustion (see `LICENSE §2(g)`).
  - Supports authorization server endpoint switching and multi-endpoint failover for online-managed licenses via newly issued `.lic` files or `--authority-url` / `OSH_AUTHORITY_URL`.
  - Ships detached GPG signatures (`.asc`) for all `MANIFEST.sha256` files, release archives, and `SHA256SUMS.txt` (`FA5C BC32 8A51 9DDD 91A8 399A 21A4 F7CD 790E 8686`).
- **`OSH-WGS v1.7.4`** (`Linux x86_64`, `Linux aarch64`, `macOS arm64` Apple Silicon M1–M5)
  - Bundles protected CPU builds of `osh`, `osh-pan`, `osh-vault`, `osh-vcfeval`, `osh-prism-map`, `osh-prism-call-v41`, and `osh-prism-call-v26` (`glibc >= 2.34`).
  - Supports read-only container mounts (`OSH_RUNTIME_DIR`), configurable temp directory (`OSH_TMPDIR`), and restricted container environments.
  - Supports authorization server endpoint switching and multi-endpoint failover for online-managed licenses via `.lic` or `--authority-url` / `OSH_AUTHORITY_URL`.
  - Ships complete verbatim upstream `SAMtools` (MIT/Expat) and `HTSlib` (MIT/Expat + Modified 3-Clause BSD for `cram/`) license files inside each Linux package.

### Documentation & Licensing

- Proprietary non-commercial evaluation `LICENSE` (v1.1) with explicit pre-activation/GitHub exemptions, **Independent Benchmarking & Publication Rights** (§2(e)), **Permitted Security Auditing & Container Execution** (§2(f)), **Permanent `OSH-Vault` Recovery** (§2(g)), and split clinical/diagnostic exclusion.
- Aligned `README.md` benchmark table with the live **[Performance Atlas](https://4humanity.ai/OSH/)** (explicitly marking `6.017×` and `60.53 MB` as **reference-assisted**, `74.98 MB` as **reference-free**, and `99.7543%` as **chr20–22 blind holdout**).
- Unified brand hierarchy: **4Humanity.ai** → **OSH (Open Science for Humanity)** → **OSH Omics Suite** (`OSH-Vault`, `OSH-WGS`).
- Added `BENCHMARKS.md`, `PRIVACY.md`, `SECURITY.md`, and `CHANGELOG.md`.

### Known Limitations

- No `.lic` keys are bundled; request via `osh@4humanity.ai`.
- This evaluation release ships CPU backends for all platforms plus the **Ascend 910B2 NPU+CPU** backend for `OSH-Vault v0.16.0` (CUDA and Apple Metal packages are separate future releases).
- Historical Atlas `OSH-Vault` highlights reflect `v0.16.1`, one minor revision ahead of distributed `v0.16.0`.
