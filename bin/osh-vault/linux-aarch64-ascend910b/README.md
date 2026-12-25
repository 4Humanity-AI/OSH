# OSH-Vault v0.16.0 (Linux `aarch64` · Ascend 910B2 NPU + CPU)

Protected binary distribution of **4Humanity.ai OSH-Vault v0.16.0** with the encrypted **Ascend 910B2 CANN + ARM NEON** neural quality coprocessor (`assets/osh-neuroq-v4-npu.oshpak`).

> **Not Open Source · Non-Commercial Only.** See [../../../LICENSE](../../../LICENSE).  
> **No license key is bundled.** Request a license key from **`osh@4humanity.ai`**.

## Compatibility & Prerequisites

- Architecture: Linux `aarch64` (`arm64`), `glibc >= 2.34` (Kunpeng + Huawei Ascend 910B2 NPU)
- Runtime: Huawei CANN 8.3+ toolkit & Ascend driver installed on host (`source <ascend-toolkit>/set_env.sh` before running `neuro-npu`)
- Permanent recovery: `decompress`, `stats`, `scrub`, `neuro-reconstruct`, and `neuro-npu decode` / `selftest` remain permanently enabled (0 quota consumed) with a valid signed `osh-vault.lic`, even after expiry or quota exhaustion.
- Online endpoint switching: override online authorization server URL(s) via `--authority-url <url[,url2]>` or `OSH_AUTHORITY_URL`.

## Quick Start

```bash
chmod +x osh-vault
sha256sum -c MANIFEST.sha256
source /usr/local/Ascend/ascend-toolkit/set_env.sh   # adjust to your CANN install path

# Free diagnostics (no quota consumed)
./osh-vault license-hwfp
./osh-vault license-status
./osh-vault neuro-npu selftest

# CPU + NPU lossless FASTQ roundtrip (requires license/osh-vault.lic)
./osh-vault compress -i reads_R1.fq -I reads_R2.fq -o base.oshv --neuro-base -t 8
./osh-vault neuro-extract -i base.oshv -o ext -t 8
./osh-vault neuro-npu encode ext out.nv4 --lanes 4096 --threads 8

# Permanent recovery / decode (0 quota consumed even after expiry)
./osh-vault neuro-npu decode ext out.nv4 dec_qual.u8 --threads 8
./osh-vault neuro-reconstruct -i ext.base.oshv --quals dec_qual.u8 -o rec_R1.fq -O rec_R2.fq
```

For full documentation, see [../../../docs/OSH-Vault.md](../../../docs/OSH-Vault.md).
