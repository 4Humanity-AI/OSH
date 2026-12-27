# OSH-WGS v1.7.4 (Linux aarch64 / arm64)

Protected binary distribution of **OSH-WGS v1.7.4** for 64-bit ARM (`aarch64`), supporting all 5 input modes (PE `FASTQ.gz`, variable-length trimmed PE, SE, `BAM`, `CRAM`) and integrated `OSH-Vault` archiving.

> **Not Open Source · Non-Commercial Only.** See [../../../LICENSE](../../../LICENSE).  
> **No license key is bundled.** Request a license key from **`osh@4humanity.ai`**.

---

## Compatibility

- Architecture: `aarch64` (`arm64`)
- Operating systems: Ubuntu 22.04 / 24.04 ARM64, Debian 12 ARM64, Rocky Linux 9 ARM64, openEuler ARM64
- All 7 core encrypted bioinformatics engines are statically linked (`musl`); `osh-wgs` and `samtools` link system `glibc`.
- Reference genome directory (`ref/`, ~20.2 GB) is not bundled; mount an existing GRCh38 reference via symlink or `--ref-dir`.

---

## Package Contents

```text
linux-aarch64/
├── osh-wgs                        # Protected runner entrypoint
├── license/
│   └── PLACE_LICENSE_HERE.txt     # Save your issued osh-wgs.lic here
├── vault/
│   ├── bin/*.oshpak               # Encrypted bioinformatics engines (static musl)
│   ├── models/weights_v26/*.oshpak# Encrypted v26 model weights
│   ├── models/weights_v41/*.oshpak# Encrypted v41 model weights
│   └── scripts/*.oshpak           # Encrypted pipeline orchestration scripts
├── bin_pub/samtools               # Public SAMtools wrapper (see THIRD_PARTY_NOTICES.md)
├── lib/samtools.bin               # Self-contained ARM64 SAMtools binary
├── models/grc-exclusions.hg38.bed # Public GRCh38 exclusion regions
├── MANIFEST.sha256                # SHA-256 integrity manifest
└── README.md                      # This guide
```

---

## 1. Setup & Integrity Verification

```bash
chmod +x osh-wgs bin_pub/samtools lib/samtools.bin
sha256sum -c MANIFEST.sha256

# Optional: link an existing GRCh38 reference directory
ln -s /path/to/ref ./ref
```

---

## 2. License Activation (No `.lic` Included)

1. Export your hardware fingerprint (does not require a license):
   ```bash
   ./osh-wgs hwfp
   ```
2. Email **`osh@4humanity.ai`** with your name, affiliation, intended non-commercial/academic/evaluation use, target platform (`OSH-WGS v1.7.4 Linux aarch64`), and the 64-character fingerprint.
3. Save the issued license file to `license/osh-wgs.lic`.
4. Confirm activation (does not consume a run):
   ```bash
   ./osh-wgs status
   ```

---

## 3. Quick Start

```bash
# Run WGS pipeline (consumes 1 run per invocation)
./osh-wgs run --mode wgs -1 sample_R1.fq.gz -2 sample_R2.fq.gz -o out/

# VCF accuracy evaluation (does not consume WGS quota)
./osh-wgs eval --help

# Invoke bundled tools directly through the protected runtime
./osh-wgs tool osh-vault -- --help
./osh-wgs tool osh-prism-map -- --help
```

---

## 4. Renewal & Recovery

- **Quota or expiration**: Replace `license/osh-wgs.lic` with a newly issued file from `osh@4humanity.ai`. Do not delete `.osh_runtime/`.
- **Sealed / locked state**: Email the tombstone file inside `.osh_runtime/` together with `./osh-wgs hwfp` output to `osh@4humanity.ai` to receive a signed recovery ticket (`.rec`), then run:
  ```bash
  ./osh-wgs recover --ticket ./repair.rec
  ```

For full documentation and input modes, see [../../../docs/OSH-WGS.md](../../../docs/OSH-WGS.md).
