# OSH-WGS v1.7.4 (macOS Apple Silicon `arm64`)

Protected binary distribution of **4Humanity.ai OSH-WGS v1.7.4** for Apple Silicon Macs (M1/M2/M3/M4/M5, CPU execution).

> **Not Open Source · Non-Commercial Only.** See [../../../LICENSE](../../../LICENSE).  
> **No license key is bundled.** Request a license key from **`osh@4humanity.ai`**.

## Compatibility

- Architecture: `arm64` (Apple Silicon M1/M2/M3/M4/M5), macOS 13+ (ad-hoc signed)
- Optional runtime tool for BAM/CRAM modes: `brew install samtools`
- Reference genome directory (`ref/`, ~20.2 GB) is not bundled; mount via `ln -s /path/to/ref ./ref` or `--ref-dir`.
- Online endpoint switching: override online authorization server URL(s) via `--authority-url <url[,url2]>` or `OSH_AUTHORITY_URL`.

## Quick Start

```bash
chmod +x osh-wgs bin_pub/samtools
shasum -a 256 -c MANIFEST.sha256

./osh-wgs hwfp
./osh-wgs status
./osh-wgs run --mode wgs -1 sample_R1.fq.gz -2 sample_R2.fq.gz -o out/
./osh-wgs eval --help
./osh-wgs tool osh-vault -- --help
```

For full documentation, see [../../../docs/OSH-WGS.md](../../../docs/OSH-WGS.md).
