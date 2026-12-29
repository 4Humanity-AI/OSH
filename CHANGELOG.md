# Changelog

All notable updates to the **4Humanity.ai OSH Omics Suite** binary distribution repository are recorded here.

---

## 2026-12-29 — OSH-Vault v0.17.6 (GitHub Releases Distribution)

- **GitHub Releases-only distribution:** New `OSH-Vault v0.17.6` archives (`windows-x86_64`, `linux-x86_64`, `linux-aarch64`, `linux-aarch64-ascend910b`) are published via **[GitHub Releases (`v0.17.6`)](https://github.com/4Humanity-AI/OSH/releases/tag/v0.17.6)** rather than committed under `bin/`. Previous `v0.16.0` and `OSH-WGS v1.7.4` packages remain in `bin/`. *macOS `arm64` `v0.17.6` is deferred.*
- **Email-bound activation (`0` quota consumed):** Added `osh-vault activate --email <registered-email>` across both offline (`SignedOffline`, cryptographic key binding) and direct HTTPS (`OnlineCloud` / `Hybrid`, end-to-end encrypted `/v1/x` with built-in `rustls` TLS on all platforms including Windows). `license-status` displays masked activation emails.
- **Hardened HTTPS/TLS client reliability (online licenses):** Raised default HTTP timeout from `5s` to `25s` (configurable via `OSH_HTTP_TIMEOUT_SECS=<3..120>`), added automatic `HTTPS_PROXY` / `HTTP_PROXY` / `ALL_PROXY` / `NO_PROXY` support (with loopback bypass), `Connection: close`, 1 automatic retry with TLS 1.2 fallback (`OSH_TLS12_ONLY=1` opt-in), and sanitized `OSH_NET_DEBUG=1` diagnostics. `SignedOffline` continues to make strictly zero network calls.
- **Exact quota accounting:** Unknown subcommands (with typo hints such as `status` → `license-status` / `stats`), subcommand `--help` / `-h`, and failed metered commands (`exit_code != 0`) consume `0` runs. Quota is only committed after a metered command succeeds (`exit_code == 0`); `hot-stream decode` is permanently free.
- **New `v0.17.6` CLI capabilities:** Added `advise`, `consume-audit`, `hot-stream`, and `--help-json`.
- **Ascend 910B2 NPU module refreshed:** Rekeyed `assets/osh-neuroq-v4-npu.oshpak` for `OSH-VAULT-0.17.6` inside the `linux-aarch64-ascend910b` archive.
- **Permanent post-expiry recovery:** `decompress`, `stats`, `scrub`, `advise`, `consume-audit`, and `neuro-reconstruct` remain permanently available (`0` quota consumed) with an activated valid signed license.
- **Detached GPG signatures & clean Windows install guidance:** All release archives, `MANIFEST.sha256` manifests, and `SHA256SUMS.txt` carry detached `.asc` signatures (`FA5C BC32 8A51 9DDD 91A8 399A 21A4 F7CD 790E 8686`). Updated `README-QUICKSTART.txt` to advise Windows users to place `osh-vault.lic` outside the package root and configure `OSH_VAULT_LICENSE` or `--license` to avoid NTFS case collision with the root `LICENSE` file.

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
