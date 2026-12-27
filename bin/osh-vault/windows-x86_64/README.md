# OSH-Vault v0.16.0 (Windows x86_64)

Protected binary distribution of **4Humanity.ai OSH-Vault v0.16.0**, a high-ratio lossless/controllable archival engine for genomic data (`FASTQ`, `FASTQ.gz`, `SAM`, `BAM`, `FASTA`, `VCF`) and general-purpose files and directories.

> **Not Open Source · Non-Commercial Only.** See [../../../LICENSE](../../../LICENSE).  
> **No license key is bundled.** Request a license key from **`osh@4humanity.ai`**.

---

## Package Contents

```text
windows-x86_64/
├── osh-vault.exe                  # Hardened thin protected launcher
├── assets/
│   ├── osh-vault-core.oshpak      # Encrypted core archival engine (do not modify)
│   └── runtime.sig                # Dual-signed (Ed25519 + ML-DSA-65) integrity manifest
├── license/
│   └── PLACE_LICENSE_HERE.txt     # Save your issued osh-vault.lic here
├── MANIFEST.sha256                # SHA-256 integrity manifest
└── README.md                      # This guide
```

---

## 1. Integrity Verification

Verify file hashes in PowerShell before running:

```powershell
Get-Content .\MANIFEST.sha256 | ForEach-Object {
    $expected, $rel = $_ -split '\s+', 2
    $actual = (Get-FileHash (Join-Path . $rel) -Algorithm SHA256).Hash.ToLower()
    if ($actual -ne $expected) { throw "Mismatch: $rel" }
    Write-Host "OK: $rel"
}
```

> Run from a writable directory, or set `$env:OSH_RUNTIME_DIR` to a writable folder for encrypted authorization state.

---

## 2. License Activation (No `.lic` Included)

1. Print your hardware fingerprint (does not require a license):
   ```powershell
   .\osh-vault.exe license-hwfp
   ```
2. Email **`osh@4humanity.ai`** with your name, affiliation, intended non-commercial/academic/evaluation use, target platform (`OSH-Vault v0.16.0 Windows x86_64`), and the 64-character fingerprint.
3. Save the issued file to `license\osh-vault.lic`.
4. Confirm activation (does not consume a run):
   ```powershell
   .\osh-vault.exe license-status
   ```

Commands that **do not** consume run quota: `--help`, `-h`, `--help-json`, `license-status`, `license-hwfp`, plus **permanent read-only recovery** (`decompress`, `stats`, `scrub` — remain permanently available even after expiry or quota exhaustion with a valid signed `.lic`).  
Commands that **do** consume 1 run per call (active license required): `compress`, `index-ref`, `query`, `transcode`, `lifecycle`, `neuro-extract`, `neuro-reconstruct`.

---

## 3. Quick Start

```powershell
# Lossless reference-free FASTQ compression & decompression (profiles: hot/warm/cool/glacier)
.\osh-vault.exe compress -i reads_R1.fq.gz -I reads_R2.fq.gz -o sample.oshv --profile cool -t 8 --json
.\osh-vault.exe decompress -i sample.oshv -o out_R1.fq -O out_R2.fq -t 8

# Reference-assisted archiving
.\osh-vault.exe index-ref --ref ref.fa.gz -o ref.oshref
.\osh-vault.exe compress -i reads_R1.fq.gz -I reads_R2.fq.gz -o sample_ref.oshv --ref ref.oshref --profile warm -t 8

# Generic single-file and directory archiving
.\osh-vault.exe compress --generic -l 9 -t 8 -i data.tar -o data.tar.oshv --json
.\osh-vault.exe decompress -i data.tar.oshv -o data.restored.tar --verify-sha256 -t 8
.\osh-vault.exe compress -i .\my_folder -o my_folder.oshv -t 8 --json
.\osh-vault.exe decompress -i my_folder.oshv -o .\my_folder_restored -t 8

# Zero-inflation metadata inspection, sequence query, transcoding, repair, lifecycle
.\osh-vault.exe stats -i sample.oshv --json
.\osh-vault.exe query -i sample.oshv --seq ACGTACGTACGT --fastq --limit 100
.\osh-vault.exe transcode -i sample.oshv -o sample.glacier.oshv --profile glacier --worm-lock --retention-days 3650 -t 8
.\osh-vault.exe scrub -i sample.glacier.oshv --heal --json
.\osh-vault.exe lifecycle -i sample.oshv --action plan --age-days 180 --access-per-month 1 --json
```

For clean JSON or stdout piping (`-o -`), license notices are written to `stderr` only. Suppress routine notices with:

```powershell
$env:OSH_VAULT_QUIET = "1"
```

---

## 4. Renewal & Recovery

- **Quota or expiration**: Replace `license\osh-vault.lic` with a newly issued file from `osh@4humanity.ai`. Do not delete `.osh_runtime\`.
- **Sealed / locked state** (triggered by clock rollback, debugger attachment, or tampering): Email the generated tombstone file inside `.osh_runtime\` together with `.\osh-vault.exe license-hwfp` output to `osh@4humanity.ai` to receive a signed recovery ticket (`.rec`), then run:
  ```powershell
  .\osh-vault.exe license-recover --ticket .\repair.rec
  ```

For full documentation, see [../../../docs/OSH-Vault.md](../../../docs/OSH-Vault.md).
