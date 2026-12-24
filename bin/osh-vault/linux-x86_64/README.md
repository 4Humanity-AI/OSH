# OSH-Vault v0.16.0 (Linux x86_64 / amd64)

Protected binary distribution of **4Humanity.ai OSH-Vault v0.16.0** — lossless/controllable genomic and general-purpose archival engine.

> **Not Open Source · Non-Commercial Only.** See [../../../LICENSE](../../../LICENSE).  
> **No license key is bundled.** Request a license key from **`osh@4humanity.ai`**.

## Compatibility & Container Mode

- Architecture: `x86_64` (`amd64`), `glibc >= 2.34` (Ubuntu 22.04/24.04, Debian 12, CentOS Stream 9, Rocky 9, Alma 9, openEuler 22.03+)
- Container-friendly: supports read-only (`:ro`) mounts and offline `--network=none` execution; set `OSH_RUNTIME_DIR=/tmp/osh_rt` if the package directory is read-only.
- Permanent recovery: `decompress`, `stats`, and `scrub` remain permanently enabled (0 quota consumed) with a valid signed `osh-vault.lic`, even after expiry or quota exhaustion.

## Quick Start

```bash
chmod +x osh-vault
sha256sum -c MANIFEST.sha256

# Free diagnostics (no license consumed)
./osh-vault license-hwfp
./osh-vault license-status
./osh-vault --help

# Compress / decompress FASTQ or general files (requires license/osh-vault.lic)
./osh-vault compress -i reads_R1.fq.gz -I reads_R2.fq.gz -o sample.oshv --profile cool -t 8 --json
./osh-vault decompress -i sample.oshv -o out_R1.fq -O out_R2.fq -t 8
```

For full documentation, see [../../../docs/OSH-Vault.md](../../../docs/OSH-Vault.md).
