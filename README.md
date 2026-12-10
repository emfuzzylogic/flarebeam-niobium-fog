# FlareBeam™ — Prove Your Pay Is Fair. Without Ever Showing Your Payroll.

> **Confidential Benchmark Intelligence as a Service on Niobium Fog™ (Fully Homomorphic Encryption)**  
> *Seattle Encrypted Compute Hackathon · OpenFHE C++ (`N=65536`) · Keyless Depth-1 (`0 MB` Eval Keys) · Verified Live on Niobium Fog™ FPGA*

---

## One-Page Executive Summary

### The Problem — The Two-Sided Secret Deadlock
Every enterprise over 100 employees now faces pay-transparency and equal-pay mandates (WA EPOA, CA, NY, EU). To audit pay equity against market benchmarks, two parties must collaborate—yet neither can expose its core asset:
- **Employers** refuse to upload raw employee payroll to a third-party SaaS cloud (breach, litigation, and discovery risk).
- **Benchmark Providers** (e.g., Mercer, Radford/Aon, Pave) refuse to ship their proprietary salary medians and risk weights to a client's browser (crown-jewel IP leakage).

Because **both sides hold secrets**, ordinary TLS/RBAC clouds and local browser JavaScript both fail.

### Our Solution — FlareBeam™ on Niobium Fog™
**FlareBeam™** breaks the deadlock using **Shape 1 Fully Homomorphic Encryption** on **Niobium Fog™**:
1. **Employer (Client Vault):** Keeps its secret key (`sk.bin`) locally, enforces `$20k–$1,000k` bounds, and encrypts 12 cohort values (6 job families × 2 cohorts) into 6 sealed ciphertexts.
2. **Niobium Fog™ FPGA (Blind Compute):** Applies the provider's proprietary benchmarks ($B_i$) and risk weights ($w_i$) directly on ciphertext via our **Keyless Depth-1 CKKS** circuit (`0 MB` rotation/relinearization keys) and returns **one compressed ciphertext**.
3. **Client-Side Decryption & Remediation:** Only the employer decrypts the 3 aggregate scores (`Score_A`, `Score_B`, `Gap_Delta`), sees `RED / YELLOW / GREEN` status, and runs encrypted **What-If Remediation** (`+$6k` → `RED → GREEN`) before committing budget.

---

## Product Walkthrough (No Install Required)

### 1. Product Overview & Animated Protocol Flow (`/`)
![FlareBeam Overview](assets/01-overview.png)

### 2. Guided Pay-Equity Audit, Live Wire Inspector & Encrypted Remediation (`/audit`)
![FlareBeam Audit & Remediation](assets/02-audit-remediation.png)

### 3. Benchmark Provider Studio — Fog V2 Multi-Tenant Ledger & Planted `sk.bin` Refusal (`/provider`)
![FlareBeam Fog V2 Provider Studio](assets/03-provider-fog-v2.png)

### 4. Cryptographic Proof — 30/30 Plaintext-Twin Eval & Honest Threat Model (`/proof`)
![FlareBeam Cryptographic Proof](assets/04-proof-eval.png)

### Who Uses FlareBeam™ (Personas & User Stories)
![FlareBeam Personas & User Stories](docs/personas_story_sheet.jpg)

---

## Alignment With Hackathon Judging Criteria

### 1. Business / Real-World Value
- **B2B2B Category:** **Confidential Benchmark Intelligence as a Service**. Pay-equity compliance screening (WA EPOA, CA/NY/EU) is an immediate, budgeted enterprise wedge.
- **Fog V2 Economics ("Publish Once, Serve Many"):** A benchmark provider publishes `fairband-v1.0` once on **The Fog V2** and bills hundreds of enterprises per zero-exposure evaluation—expanding cleanly into **insurance underwriting, bank portfolio risk, and hospital operational benchmarking**.

### 2. Novelty
- **Passes the Two-Sided Secret Test:** Defeats *"why not run this in browser JavaScript?"* because both client payroll and server benchmark weights must remain confidential.
- **Keyless Depth-1 CKKS Breakthrough (`0 MB` Eval Keys):** By packing each job family into `[Cohort A, Cohort B, A-B]` in `$k USD` and precomputing $w_i / B_i$ in plaintext server-side, FlareBeam™ eliminates **all** rotation keys (`rk.bin`) and relinearization keys (`mk.bin`)—cutting hundreds of MB of upload latency down to **0 MB**.
- **Stateful Encrypted Remediation Loop:** Employers don't stop at a static score; they simulate targeted pay adjustments under FHE and verify `RED → GREEN` before execution.

### 3. Runs on the Fog (Live FPGA Proof)
Every workload ran end-to-end on live Niobium Fog™ FPGA hardware (`dal1-fog-lb-01.nio41.co`, `N=65536`, `--target=FOG`, `129` FHETCH instructions, `0 MB` eval keys):

| Workload | Live Fog Job ID | Decrypted `gap_delta` | Risk Band | Plaintext Twin | Wall Time |
|---|---|---|---|---|---|
| **Acme Tech (`employer_a`)** | `428f7e5e-c2d9-4f89-8aee-e4029d1ccc0d` | `+0.056310` | `RED` | `MATCH (2.507e-6)` | `5.276 s` |
| **Acme Tech (+$6k Remediated)** | `2de985e3-ec5a-462c-a09b-82e2e003db76` | `+0.010313` | `GREEN` | `MATCH (2.507e-6)` | `5.899 s` |
| **Cascade Health (`employer_b`)** | `b205df89-38ed-42fe-9a02-cfd1a319aaf5` | `+0.006614` | `GREEN` | `MATCH (2.584e-6)` | `10.509 s` |

- **Local Modes (`employer_a`):** `--cpu` (`0.507 s`), `--sim` hollow (`0.678 s`, `21.00 MiB` peak), `--sim-full` real math (`0.753 s`) — all `MATCH (2.507e-6)`.
- **30-Case Validation Sweep (`design/twin_and_eval.py`):** `30 / 30 PASS` | `0` risk-band flips | `max_abs_err = 2.671e-06`.

### 4. Privacy Model (What Is Protected From Whom)

| Asset | Employer (Client Vault) | Niobium Fog™ / Benchmark Provider |
|---|---|---|
| Raw compensation (`12` cohort values) | Plaintext (`employer_*.json`) | **Ciphertext only** (`ct_fam_0..5.bin`, 0 bytes plaintext) |
| Decryption secret key (`sk.bin`) | **Held locally only** | **Never sent** (`fairband_server` aborts `exit 1` if present) |
| Benchmark medians & weights (`B_i, w_i`) | **Never shipped to client** | Server-only (`model_server_only.json`) |
| Final 3 aggregate risk scores | **Decrypts locally** | **Ciphertext only** (`ct_result.bin`) |

- **Enforced Boundary (Not Just a Claim):** Separate `client_home` and `server_home` directories, Stage 8 two-process HTTP wrapper (`demo/fog_server_http.py` logging byte counts only), and an automated **Planted `sk.bin` Negative Test** (`exit 1`).
- **Honest Limitations:** (1) FlareBeam™ is a *compensation-risk screening indicator*, not a legal compliance determination. (2) FHE protects weights on each evaluation, not against unlimited adaptive chosen-input model extraction; production enforces one-shot audit quotas and tenant rate limits.

---

## Tech Stack & Architecture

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
- **Documentation:** [DESIGN.md](docs/DESIGN.md) · [THREAT_MODEL.md](docs/THREAT_MODEL.md) · [RESULTS.md](docs/RESULTS.md) · [PRD.md](docs/PRD.md) · [JUDGE_QA.md](docs/JUDGE_QA.md) · [SPEAKER_NOTES.md](docs/SPEAKER_NOTES.md)
