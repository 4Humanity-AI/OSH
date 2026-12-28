# OSH-Vault User Guide (`v0.17.6` & `v0.16.0`)

`osh-vault` (`osh-vault.exe` on Windows) is the protected binary distribution of **4Humanity.ai OSH (Open Science for Humanity) — OSH-Vault** (`v0.17.6` latest via GitHub Releases; `v0.16.0` retained in `bin/`), a lossless and controllable archival engine for genomic data (`FASTQ`, `FASTQ.gz`, `SAM`, `BAM`, `FASTA`, `VCF`) and general-purpose files and directories.

> **Proprietary Evaluation Software — Research Use Only.** Commercial and clinical/diagnostic uses are excluded. Independent benchmarking & publication of findings (including negative results) are explicitly permitted under [LICENSE §2(e)](../LICENSE).  
> **License required:** Review [PRIVACY.md](../PRIVACY.md), then email **`osh@4humanity.ai`** to obtain `osh-vault.lic`.  
> **Permanent archive recovery:** With an activated valid signed `osh-vault.lic` (even after expiry or quota exhaustion), `decompress`, `stats`, `scrub`, `advise`, `consume-audit`, and `neuro-reconstruct` remain **permanently available with zero quota consumed** ([LICENSE §2(g)](../LICENSE)). Always retain independent backups for critical datasets.

---

## 1. Supported Platforms

| Package | Version | Platform | Status |
| --- | --- | --- | --- |
| `osh-vault-v0.17.6-windows-x86_64.zip` (GitHub Releases) | `v0.17.6` | Windows `x86_64` | Latest |
| `osh-vault-v0.17.6-linux-x86_64.tar.gz` (GitHub Releases) | `v0.17.6` | Linux `x86_64` (`amd64`, `glibc >= 2.34`) | Latest |
| `osh-vault-v0.17.6-linux-aarch64.tar.gz` (GitHub Releases) | `v0.17.6` | Linux `aarch64` (`arm64`) | Latest |
| `osh-vault-v0.17.6-linux-aarch64-ascend910b.tar.gz` (GitHub Releases) | `v0.17.6` | Linux `aarch64` · Ascend 910B2 NPU + CPU (CANN 8.3+) | Latest |
| `bin/osh-vault/windows-x86_64/` | `v0.16.0` | Windows `x86_64` | Previous |
| `bin/osh-vault/linux-x86_64/` | `v0.16.0` | Linux `x86_64` (`amd64`, `glibc >= 2.34`) | Previous |
| `bin/osh-vault/linux-aarch64/` | `v0.16.0` | Linux `aarch64` (`arm64`) | Previous |
| `bin/osh-vault/linux-aarch64-ascend910b/` | `v0.16.0` | Linux `aarch64` · Ascend 910B2 NPU + CPU (CANN 8.3+) | Previous |
| `bin/osh-vault/macos-arm64/` | `v0.16.0` | macOS `arm64` (Apple Silicon M1–M5) | Previous (`v0.17.6` deferred) |

---

## 2. Directory Layout & Integrity Check

```text
<platform>/
├── osh-vault (or osh-vault.exe)   # Hardened thin protected launcher
├── assets/
│   ├── osh-vault-core.oshpak      # Encrypted core archival engine (do not edit or delete)
│   ├── runtime.sig                # Dual-signed (Ed25519 + ML-DSA-65) launcher integrity manifest
│   └── osh-neuroq-v4-npu.oshpak   # Encrypted NPU module (Ascend 910B2 package only)
├── license/
│   └── PLACE_LICENSE_HERE.txt     # Save your issued osh-vault.lic in this folder
├── MANIFEST.sha256                # SHA-256 checksums for all package files
└── README.md                      # Quick reference
```

Verify checksums before use:

- Linux: `chmod +x osh-vault && sha256sum -c MANIFEST.sha256`
- macOS: `chmod +x osh-vault && shasum -a 256 -c MANIFEST.sha256`
- Windows PowerShell:
  ```powershell
  Get-Content .\MANIFEST.sha256 | ForEach-Object {
      $expected, $rel = $_ -split '\s+', 2
      $actual = (Get-FileHash (Join-Path . $rel) -Algorithm SHA256).Hash.ToLower()
      if ($actual -ne $expected) { throw "Checksum mismatch: $rel" }
      Write-Host "OK: $rel"
  }
  ```

For read-only containers (`:ro` mounts), set `OSH_RUNTIME_DIR=/tmp/osh_rt` (otherwise OSH-Vault automatically falls back to `$XDG_STATE_HOME/osh_runtime`, `$HOME/.local/state/osh_runtime`, or the system temp directory).

---

## 3. License Activation & Quota Rules

1. Export your hardware fingerprint (works without a license):
   ```bash
   ./osh-vault license-hwfp    # Windows: .\osh-vault.exe license-hwfp
   ```
2. Send your applicant email address, affiliation, intended non-commercial/academic/evaluation use, target package (`OSH-Vault v0.17.6` + platform), and the 64-character fingerprint to **`osh@4humanity.ai`**.
3. Save the received `osh-vault.lic`:
   - **Linux:** `mkdir -p ./license && mv osh-vault.lic ./license/osh-vault.lic` (or `export OSH_VAULT_LICENSE=/path/to/osh-vault.lic`).
   - **Windows (important):** because the package root already contains `LICENSE` and Windows NTFS is case-insensitive, do **not** create a `license\` folder inside the package root. Place it elsewhere and set `OSH_VAULT_LICENSE` (or pass `--license <path>`):
     ```powershell
     mkdir "$env:USERPROFILE\.osh" -Force
     Move-Item osh-vault.lic "$env:USERPROFILE\.osh\osh-vault.lic"
     $env:OSH_VAULT_LICENSE = "$env:USERPROFILE\.osh\osh-vault.lic"
     ```
4. **Activate with your registered applicant email (`v0.17.6+`, 0 quota consumed):**
   ```bash
   ./osh-vault activate --email you@institution.edu    # Windows: .\osh-vault.exe activate --email you@institution.edu
   ```
   Supports offline (`SignedOffline`, air-gapped cryptographic key binding), direct HTTPS (`OnlineCloud` / `Hybrid`, end-to-end encrypted `/v1/x` using built-in `rustls` TLS — no SSH tunnel required), and `HardwareDongle` modes as specified in the issued `.lic`.
5. Confirm status (0 quota consumed):
   ```bash
   ./osh-vault license-status    # Windows: .\osh-vault.exe license-status
   ```

### Quota Accounting & Permanent Post-Expiry Recovery

| Command Group | Active License | Expired / Quota-Exhausted License |
| --- | --- | --- |
| `--help`, `-h`, `--help-json`, `activate`, `license-status`, `license-hwfp` | Free (0 runs) | Free (0 runs) |
| **`decompress`, `stats`, `scrub`, `advise`, `consume-audit`, `neuro-reconstruct`, `neuro-npu decode` / `selftest`** | **Free (0 runs)** | **Permanently allowed (0 runs)** |
| `compress`, `hot-stream`, `transcode`, `index-ref`, `query`, `lifecycle`, `neuro-extract` | Consumes 1 run | Blocked until renewed |

> Permanent recovery still requires a valid dual-signed `osh-vault.lic` (matching hardware binding if bound) and an unsealed, untampered installation.

---

## 4. Command Reference

```bash
# v0.17.6 advisory, consumption audit & streaming helpers
./osh-vault --help-json
./osh-vault advise -i reads_R1.fq.gz -I reads_R2.fq.gz --json
./osh-vault consume-audit --mode fastq -i reads_R1.fq.gz --json
./osh-vault hot-stream --help

# Reference-free lossless FASTQ compression & decompression (hot/warm/cool/glacier)
./osh-vault compress -i reads_R1.fq.gz -I reads_R2.fq.gz -o sample.oshv --profile cool -t 8 --json
./osh-vault decompress -i sample.oshv -o out_R1.fq -O out_R2.fq -t 8

# Reference-assisted compression (build reusable .oshref once)
./osh-vault index-ref --ref ref.fa.gz -o ref.oshref
./osh-vault compress -i reads_R1.fq.gz -I reads_R2.fq.gz -o sample_ref.oshv --ref ref.oshref --profile warm -t 8

# Single-file & directory lossless archiving
./osh-vault compress --generic -l 9 -t 8 -i data.tar -o data.tar.oshv --json
./osh-vault decompress -i data.tar.oshv -o data.restored.tar --verify-sha256 -t 8
./osh-vault compress -i ./my_folder -o my_folder.oshv -t 8 --json
./osh-vault decompress -i my_folder.oshv -o ./my_folder_restored -t 8

# Zero-inflation metadata, sequence query, tier transcoding, self-healing & lifecycle
./osh-vault stats -i sample.oshv --json
./osh-vault query -i sample.oshv --seq ACGTACGTACGT --fastq --limit 100
./osh-vault transcode -i sample.oshv -o sample.glacier.oshv --profile glacier --worm-lock --retention-days 3650 -t 8
./osh-vault scrub -i sample.glacier.oshv --heal --json
./osh-vault lifecycle -i sample.oshv --action plan --age-days 180 --access-per-month 1 --json
```

All authorization messages are written strictly to `stderr` so `stdout` stays clean for `--json` and `-o -`. Suppress routine notices with `OSH_VAULT_QUIET=1`.

---

## 5. Renewal, Recovery & FAQ

- **How do I renew after quota exhaustion or expiration?**  
  Request a new `osh-vault.lic` from `osh@4humanity.ai` and overwrite `license/osh-vault.lic`. Do not delete `.osh_runtime/`.
- **How do I switch authorization endpoints (online-managed licenses)?**  
  Install a newly issued `osh-vault.lic` containing the updated endpoint URL(s) (comma-separated failover URLs supported), or pass `--authority-url <url[,url2]>` / set `OSH_AUTHORITY_URL` at runtime.
- **What if the binary enters a `SEALED` / `LOCKED` state?**  
  Send the tombstone file generated inside `.osh_runtime/` (or `$OSH_RUNTIME_DIR`) along with `./osh-vault license-hwfp` output to `osh@4humanity.ai` for a signed recovery ticket (`.rec`), then run:
  ```bash
  ./osh-vault license-recover --ticket ./repair.rec
  ```
- **Offline verification:** Offline-issued licenses perform zero network calls and support passive `strace -f -e trace=network` verification on Linux.
