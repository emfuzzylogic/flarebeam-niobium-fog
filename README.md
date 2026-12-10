# FlareBeam™ — Prove Your Pay Is Fair. Without Ever Showing Your Payroll.

> **Confidential Benchmark Intelligence as a Service on Niobium Fog™ (Fully Homomorphic Encryption)**  
> *OpenFHE C++ (`N=65536`) · Keyless Depth-1 (`0 MB` Eval Keys) · Verified Live on Niobium Fog™ FPGA*

---

## The Business Problem

Every enterprise over 100 employees faces pay-transparency and equal-pay mandates (WA EPOA, CA, NY, EU). To benchmark pay equity, two parties must collaborate—yet neither can expose its core asset:
- **Employers** cannot upload raw employee payroll to a third-party SaaS cloud (breach, litigation, and discovery risk).
- **Benchmark Providers** cannot ship proprietary salary medians and risk weights to a client's browser (IP leakage).

![FlareBeam™ Personas & User Stories](assets/personas_story_sheet.jpg)

---

## Our Solution — FlareBeam™ on Niobium Fog™

**FlareBeam™** computes compensation-risk benchmarks on encrypted data inside **Niobium Fog™**:
1. **Employer (Client Vault):** Keeps `sk.bin` locally, enforces `$20k–$1,000k` bounds, and encrypts 12 cohort values (6 job families × 2 cohorts) into 6 ciphertexts.
2. **Niobium Fog™ FPGA (Blind Compute):** Applies the provider's private benchmarks ($B_i$) and risk weights ($w_i$) on ciphertext via **Keyless Depth-1 CKKS** (`0 MB` eval-key upload) and returns **1 compressed ciphertext**.
3. **Client-Side Decryption & Remediation:** Only the employer decrypts the 3 aggregate scores (`Score_A`, `Score_B`, `Gap_Delta`) and simulates targeted **+$6k** adjustments under encryption (`RED → GREEN`).

---

## Product Walkthrough (No Install Required)

### 1. Overview & Protocol Flow (`/`)
![FlareBeam Overview](assets/01-overview.png)

### 2. Guided Pay-Equity Audit, Wire Inspector & Remediation (`/audit`)
![FlareBeam Audit & Remediation](assets/02-audit-remediation.png)

### 3. Benchmark Provider Studio — Fog V2 Multi-Tenant Ledger (`/provider`)
![FlareBeam Fog V2 Provider Studio](assets/03-provider-fog-v2.png)

### 4. Cryptographic Proof — 30/30 Plaintext-Twin Eval (`/proof`)
![FlareBeam Cryptographic Proof](assets/04-proof-eval.png)

---

## Key Capabilities & Verification

- **B2B2B Market & Fog V2 Fit:** Benchmark providers publish `fairband-v1.0` once and serve multiple enterprises with zero plaintext exposure—expanding from pay-equity screening to insurance, banking, and healthcare benchmarking.
- **Two-Sided Secret Architecture:** Both client payroll and server benchmark weights remain confidential; **Keyless Depth-1 CKKS** eliminates rotation (`rk.bin`) and relinearization (`mk.bin`) keys (**0 MB** eval-key upload).
- **Live Niobium Fog™ FPGA Runs (`dal1-fog-lb-01.nio41.co`, `N=65536`, `--target=FOG`):**

| Workload | Live Fog Job ID | Decrypted `gap_delta` | Risk Band | Plaintext Twin | Wall Time |
|---|---|---|---|---|---|
| **Acme Tech (`employer_a`)** | `428f7e5e-c2d9-4f89-8aee-e4029d1ccc0d` | `+0.056310` | `RED` | `MATCH (2.507e-6)` | `5.276 s` |
| **Acme Tech (+$6k Remediated)** | `2de985e3-ec5a-462c-a09b-82e2e003db76` | `+0.010313` | `GREEN` | `MATCH (2.507e-6)` | `5.899 s` |
| **Cascade Health (`employer_b`)** | `b205df89-38ed-42fe-9a02-cfd1a319aaf5` | `+0.006614` | `GREEN` | `MATCH (2.584e-6)` | `10.509 s` |

- **30-Case Eval (`design/twin_and_eval.py`):** `30 / 30 PASS` · `0` band flips · `max_abs_err = 2.671e-06`.
- **Enforced Privacy Boundary:** `sk.bin` stays on client (`fairband_server` aborts `exit 1` if present in `server_home`); Stage 8 two-process HTTP wrapper logs byte counts only.
- **Honest Limitations:** Screening indicator only (not a legal determination). Production deployments add one-shot audit quotas and rate limits to mitigate adaptive chosen-input queries.

---

## Tech Stack

```mermaid
flowchart LR
    subgraph Client["Employer Trusted Vault (sk.bin Local)"]
        A["12 Cohort Salaries (6 Families x 2 Cohorts)"] --> B["fairband_encrypt (Bounds $20k-$1,000k)"]
        F["fairband_decrypt (sk.bin)"] --> G["3 Aggregate Scores + Risk Band + Remediation"]
    end
    subgraph Fog["Niobium Fog™ FPGA (dal1-fog-lb-01 · N=65536)"]
        C["6 Sealed Ciphertexts (0 MB Eval Keys)"] --> D["Keyless Depth-1 CKKS + Private Benchmarks (B_i, w_i)"]
        D --> E["1 Compressed Ciphertext (ct_result.bin)"]
    end
    B -->|"Ciphertext Only"| C
    E -->|"Ciphertext Only"| F
```

---

## 60-Second Quickstart
```powershell
# 1. Run 30-case Plaintext Reference & Faithful Twin eval
python design/twin_and_eval.py

# 2. Build & run all 4 modes on Niobium Fog VM (OpenFHE C++)
.\vm.cmd "cmake -S . -B build && cmake --build build -j"
.\vm.cmd "./run_test.sh --cpu"
.\vm.cmd "./run_test.sh --sim"
.\vm.cmd "./run_test.sh --sim-full"
.\vm.cmd "./run_test.sh"

# 3. Launch Multi-Page Editorial SaaS App & 16:9 Companion Deck
cd web && python -m uvicorn server:app --port 8001
```
- **Product App:** `http://127.0.0.1:8001/` (`/`, `/audit`, `/provider`, `/proof`) · **Companion Deck:** `http://127.0.0.1:8001/deck`
