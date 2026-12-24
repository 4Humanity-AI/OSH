# Third-Party Notices

This distribution contains proprietary binaries created by **4Humanity.ai** (`OSH-Vault`, `OSH-WGS`, and encrypted `.oshpak` runtime modules), which are governed by the repository [LICENSE](LICENSE).

Third-party open-source components and public reference data retain their own applicable terms and copyright notices. Complete upstream license texts for the bundled SAMtools and HTSlib components are shipped in BOTH the repository root (`third_party_licenses/`) and inside every distributed `OSH-WGS` Linux package (`third_party_licenses/`).

---

## Bundled Third-Party Components

| Package and Path | Component & Version | License | Origin & Copyright | Modifications |
| --- | --- | --- | --- | --- |
| `bin/osh-wgs/linux-x86_64/lib/samtools.bin` | **SAMtools `1.25`** (links bundled `lib/libhts.so.3`) | MIT/Expat | [samtools/samtools](https://github.com/samtools/samtools) · Copyright (C) 2008–2026 Genome Research Ltd. | Unmodified upstream binary |
| `bin/osh-wgs/linux-x86_64/lib/libhts.so.3` | **HTSlib `1.25`** | **MIT/Expat** (general) + **Modified 3-Clause BSD** (`cram/` subdirectory) | [samtools/htslib](https://github.com/samtools/htslib) · Copyright (C) 2012–2026 Genome Research Ltd. | Unmodified upstream shared library |
| `bin/osh-wgs/linux-aarch64/lib/samtools.bin` | **SAMtools** with embedded **HTSlib `1.22.1`** | **MIT/Expat** (general) + **Modified 3-Clause BSD** (`cram/` subdirectory) | [samtools/samtools](https://github.com/samtools/samtools) & [samtools/htslib](https://github.com/samtools/htslib) · Copyright (C) 2008–2025 Genome Research Ltd. | Unmodified upstream binary |
| `bin/osh-wgs/*/bin_pub/samtools` | POSIX launcher wrapper script | Repository [LICENSE](LICENSE) (separate from upstream SAMtools) | 4Humanity.ai | Sets `LD_LIBRARY_PATH` and invokes bundled `lib/samtools.bin` (or system `/usr/bin/samtools`) |
| `bin/osh-wgs/*/models/grc-exclusions.hg38.bed` | **GRCh38 GRC Exclusion Regions** (`GCA_000001405.15_GRCh38_GRC_exclusions.bed`, 14 intervals) | Public Domain (U.S. Government / NCBI resource) | [NCBI GenBank FTP](https://ftp.ncbi.nlm.nih.gov/genomes/all/GCA/000/001/405/GCA_000001405.15_GRCh38/seqs_for_alignment_pipelines.ucsc_ids/GCA_000001405.15_GRCh38_GRC_exclusions.bed) | Unmodified (SHA-256: `21461985b140ba2075e30395ffe6b8be010186b6bfe0794eddd641b1fba7bef7`) |

---

## Shipped Upstream License Texts

Every `OSH-WGS` Linux package and this repository include the complete verbatim upstream license files (including the **Modified 3-Clause BSD** notice required for binary redistribution of HTSlib's `cram/` code):

- [`third_party_licenses/SAMtools-LICENSE.txt`](third_party_licenses/SAMtools-LICENSE.txt) — MIT/Expat License (Copyright Genome Research Ltd.)
- [`third_party_licenses/HTSlib-LICENSE.txt`](third_party_licenses/HTSlib-LICENSE.txt) — MIT/Expat License (general) **and** Modified 3-Clause BSD License (`cram/` subdirectory, Copyright Genome Research Ltd.)

## Scope Note

All proprietary `OSH-Vault` and `OSH-WGS` binaries and encrypted `.oshpak` modules contain no GPL/AGPL copyleft dependencies. Questions regarding third-party notices or attribution may be sent to **`osh@4humanity.ai`**.
