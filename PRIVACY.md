# Privacy & Hardware Fingerprint Disclosure

This notice explains what information is read locally by the optional machine-fingerprint command (`license-hwfp` / `hwfp`), what information you voluntarily submit when applying for a license at **[osh@4humanity.ai](mailto:osh@4humanity.ai)**, how it is handled, and how to request deletion.

---

## 1. What the Fingerprint Command Reads Locally

Running `./osh-vault license-hwfp`, `.\osh-vault.exe license-hwfp`, or `./osh-wgs hwfp` **does not transmit any data over the network**. It reads platform identifiers strictly on your local machine and hashes them locally with a one-way cryptographic hash into a **64-character hexadecimal digest**:

| Operating System | Local Fields Hashed (One-Way Cryptographic Hash) |
| --- | --- |
| **Linux** | DMI `product_uuid` and `board_serial` (if readable), `/etc/machine-id` (or D-Bus machine-id), CPU model/vendor/family summary from `/proc/cpuinfo`, first sorted non-partition disk ID from `/dev/disk/by-id`, sorted non-virtual network interface MAC addresses (excluding `lo`, `docker*`, `veth*`, `br-*`, `cni*`, `flannel*`, `virbr*`) |
| **Windows** | Registry `MachineGuid`, system drive volume serial number, `COMPUTERNAME` / `USERDOMAIN`, `PROCESSOR_IDENTIFIER` |
| **macOS** | `IOPlatformUUID`, `IOPlatformSerialNumber`, `machdep.cpu.brand_string`, hostname fallback if unavailable |

- **No geolocation, user files, genomic sequences, environment secrets, or browsing data are read.**
- The **only** identifier you are asked to send for a machine-bound license is the resulting **64-hex hash** — do **not** email raw JSON output, disk IDs, MAC addresses, or hardware inventories. (`./osh-wgs hwfp` prints raw JSON below the hash for local diagnostics only; copy **only** the `hw_fp_hash_hex` line.)

---

## 2. Network Activity & Telemetry

- **Offline-issued licenses** perform **zero automatic network connections** and send **zero telemetry**.
- Online-managed licenses (only if explicitly requested and agreed upon in writing) connect exclusively to the configured authorization endpoint to sync quota/lease state.

---

## 3. Email Application Data, Retention & Deletion

When you email **`osh@4humanity.ai`** to request or renew a license:

- **What we store:** Your contact name/affiliation, institutional email, stated non-clinical evaluation purpose, approved package/tier/quota, and (when machine-bound) the 64-hex fingerprint hash.
- **Who can access it:** Authorized 4Humanity.ai licensing administrators only. We do **not** sell or share applicant contact details with third parties.
- **Retention:** Records are retained for the duration of the active license/evaluation plus up to 12 months for renewal, audit, and abuse-prevention recordkeeping, unless earlier deletion is requested or applicable law requires otherwise.
- **Deletion requests:** Email **`osh@4humanity.ai`** with subject `OSH Privacy / Deletion Request`. We will delete your contact record and fingerprint hash (note that revoking/deleting a fingerprint prevents re-issuing or recovering keys bound to it).

---

## 4. Containers, WSL2, Shared Clusters & Machine Changes

- Inside **containers** or **WSL2**, some host identifiers may be virtualized or absent; keep the container environment consistent while evaluating, or explicitly note `Container` / `Shared cluster` / `WSL2` in your request so an appropriate license scope can be approved.
- If you **replace hardware or migrate machines**, email `osh@4humanity.ai` to request a replacement license key bound to the new fingerprint.
