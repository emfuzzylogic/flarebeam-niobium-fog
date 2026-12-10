# FlareBeam™ — End-to-End Customer Journey Map
*Synthesized using `pm-skills/discover-journey-map` (Hypothetical / Hackathon-Grounded)*

## Executive Summary
FlareBeam™ serves two distinct personas who are currently deadlocked: (1) **Sarah, VP of People / General Counsel** at a 500-person tech company facing WA EPOA & CA pay-transparency audits, and (2) **Marcus, Product Lead at a Compensation Benchmark Provider** who wants to monetize proprietary salary bands without giving away raw IP. The **Moment of Truth** is Step 2 of the Employer Audit: watching 6 sealed ciphertext envelopes travel to Niobium Fog™ (`0 MB` eval keys, `sk.bin` absent) and decrypting a **RED (-5.63% gap)** flag locally—followed by an interactive **+$6k Remediation** that flips **RED → GREEN** under encryption.

## Persona 1: Sarah (Employer VP of People / General Counsel)
1. **Discover (`/`)**: Lands on an editorial product page—sees the Two-Sided Secret Stalemate illustrated visually, clicks **"Start Private Pay Audit →"**.
2. **Step 1 — Vault & Input (`/audit`)**: Selects *Acme Tech* (or edits 6 job families), watches local key generation (`sk.bin` locked to client).
3. **Step 2 — Blind Fog Compute (`/audit`)**: Dispatches 6 sealed ciphertexts to `dal1-fog-lb-01.nio41.co` (`20.98 MB`, `0 MB` eval keys).
4. **Step 3 — Executive Report & Remediation (`/audit`)**: Decrypts **RED** risk gauge locally, adjusts the **Remediation Slider** (`+$6k` to Cohort B), re-runs under encryption, and watches the gauge animate **RED → GREEN** alongside a **Privileged GC Memo**.

## Persona 2: Marcus (Benchmark Provider Product Lead)
1. **Publish Once (`/provider`)**: Hosts `flairbeam-v1.0` on **The Fog V2**—proprietary medians & weights stay server-side.
2. **Multi-Tenant Ledger (`/provider`)**: Watches Acme Tech, Acme Remediated, and Cascade Health audits arrive as opaque SHA-256 ciphertext hashes (**0 bytes plaintext exposed**).
3. **Security Shield (`/provider`)**: Runs the **Planted `sk.bin` Attack Test** to prove `flairbeam_server` aborts (`exit 1`) if a secret key ever touches server storage.
