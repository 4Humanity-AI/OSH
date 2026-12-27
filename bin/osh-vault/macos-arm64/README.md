# OSH-Vault v0.16.0 (macOS Apple Silicon `arm64`)

Protected binary distribution of **4Humanity.ai OSH-Vault v0.16.0** for Apple Silicon Macs (M1/M2/M3/M4/M5) — lossless/controllable genomic and general-purpose archival engine.

> **Not Open Source · Non-Commercial Only.** See [../../../LICENSE](../../../LICENSE).  
> **No license key is bundled.** Request a license key from **`osh@4humanity.ai`**.

## Compatibility & Recovery

- Architecture: `arm64` (Apple Silicon M1/M2/M3/M4/M5), macOS 13+ (ad-hoc signed).
- Permanent recovery: `decompress`, `stats`, and `scrub` remain permanently enabled (0 quota consumed) with a valid signed `osh-vault.lic`, even after expiry or quota exhaustion.
- Online endpoint switching: override online authorization server URL(s) via `--authority-url <url[,url2]>` or `OSH_AUTHORITY_URL`.

## Quick Start

```bash
chmod +x osh-vault
shasum -a 256 -c MANIFEST.sha256

# Free diagnostics (no license consumed)
./osh-vault license-hwfp
./osh-vault license-status
./osh-vault --help

# Compress / decompress FASTQ or general files (requires license/osh-vault.lic)
./osh-vault compress -i reads_R1.fq.gz -I reads_R2.fq.gz -o sample.oshv --profile cool -t 8 --json
./osh-vault decompress -i sample.oshv -o out_R1.fq -O out_R2.fq -t 8
```

For full documentation, see [../../../docs/OSH-Vault.md](../../../docs/OSH-Vault.md).
