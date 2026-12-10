# FlareBeam™ — Prove Your Pay Is Fair. Without Ever Showing Your Payroll.

**FlareBeam™** is **Confidential Benchmark Intelligence as a Service** built on **Niobium Fog™** (Fully Homomorphic Encryption).

Every enterprise over 100 people faces pay-transparency and equal-pay laws—but legal won't upload raw employee salaries to a third-party cloud, and benchmark providers won't give away their proprietary salary tables. **FlareBeam™** breaks that deadlock: your payroll stays encrypted in use on Niobium Fog™ FPGAs, their benchmark model stays private on the server, and only you decrypt the answer.

![FlareBeam™ Personas & User Stories](docs/personas_story_sheet.jpg)

---

## Tech Stack & Two-Sided Secret Architecture

```mermaid
flowchart LR
    subgraph Client["Employer Trusted Vault (sk.bin Local)"]
        A["12 Cohort Salaries (6 Families x 2 Cohorts)"] --> B["fairband_encrypt (Bounds $20k-$1,000k)"]
        F["fairband_decrypt (sk.bin)"] --> G["3 Aggregate Scores + Risk Band + GC Memo"]
    end
    subgraph Fog["Niobium Fog™ FPGA (dal1-fog-lb-01 · N=65536)"]
        C["6 Sealed Ciphertexts (0 MB Eval Keys)"] --> D["Keyless Depth-1 CKKS + Private Benchmarks (B_i, w_i)"]
        D --> E["1 Compressed Ciphertext (ct_result.bin)"]
    end
    B -->|"Ciphertext Only"| C
    E -->|"Ciphertext Only"| F
```

- **FHE Engine:** OpenFHE C++ (`CKKS`, `N=65536`, **Keyless Depth-1** → `0 MB` rotation/relin key upload, `cc->Compress(acc, 1)`)
- **Security Boundary:** Two-process HTTP boundary (`demo/fog_server_http.py`), planted-`sk.bin` refusal (`exit 1`), client-side bounds check
- **Product & Demo:** FastAPI + Warm-Editorial 4-Page SaaS (`/`, `/audit`, `/provider`, `/proof`) + 16:9 `frontend-slides` Companion Deck (`/deck`)

---

## Proven on Live Niobium Fog™ FPGA Hardware (`dal1-fog-lb-01.nio41.co`)
| Workload | Live Fog Job ID | Decrypted `gap_delta` | Risk Band | Plaintext Twin | Wall Time |
|---|---|---|---|---|---|
| **Acme Tech (`employer_a`)** | `428f7e5e-c2d9-4f89-8aee-e4029d1ccc0d` | `+0.056310` | `RED` | `MATCH (2.507e-6)` | `5.276 s` |
| **Acme Tech (+$6k Remediated)** | `2de985e3-ec5a-462c-a09b-82e2e003db76` | `+0.010313` | `GREEN` | `MATCH (2.507e-6)` | `5.899 s` |
| **Cascade Health (`employer_b`)** | `b205df89-38ed-42fe-9a02-cfd1a319aaf5` | `+0.006614` | `GREEN` | `MATCH (2.584e-6)` | `10.509 s` |

- **30-Case Eval (`design/twin_and_eval.py`):** `30 / 30 PASS` | `0` band flips | `max_abs_err = 2.671e-06`

---

## 60-Second Quickstart
```powershell
# 1. Verify 30/30 Plaintext Reference & Faithful Twin
python design/twin_and_eval.py

# 2. Build & Run on Niobium Fog VM (OpenFHE C++)
.\vm.cmd "cmake -S . -B build && cmake --build build -j"
.\vm.cmd "./run_test.sh --cpu"
.\vm.cmd "./run_test.sh --sim"
.\vm.cmd "./run_test.sh --sim-full"
.\vm.cmd "./run_test.sh"

# 3. Launch Multi-Page Editorial SaaS App & Companion Deck
cd web && python -m uvicorn server:app --port 8001
```
- **Product App:** `http://127.0.0.1:8001/` (`/`, `/audit`, `/provider`, `/proof`)
- **Companion Deck:** `http://127.0.0.1:8001/deck`

## Honest Limitation
FlareBeam™ is a **compensation-risk screening indicator**, not a legal compliance determination. FHE protects inputs and model weights during evaluation, but does not by itself prevent adaptive chosen-input model extraction; production deployments add one-shot audit quotas and tenant rate limits.
