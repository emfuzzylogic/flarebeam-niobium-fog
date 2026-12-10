# FlareBeam™ — Product Requirements Document (PRD)
*Authored using `pm-skills/deliver-prd` & `get-shit-done` verification discipline*

## 1. Problem Summary
Enterprises face urgent pay-equity & transparency mandates (WA EPOA, CA/NY/EU), yet face a **Two-Sided Secret Stalemate**:
- **Employers** refuse to upload raw employee compensation tables to third-party SaaS clouds.
- **Benchmark Providers** (e.g., Mercer, Radford, Pave) refuse to ship their proprietary salary medians and risk weights to client browsers.
Because both sides hold commercially/legally sensitive secrets, ordinary TLS/RBAC clouds and local browser JS both fail.

## 2. Goals & Success Metrics
| Metric | Baseline | FlareBeam™ Target | Verification |
|---|---|---|---|
| **Plaintext-Twin Accuracy** | Ground-truth IEEE-754 | `max_abs_err < 1e-5`, `0` band flips | `design/twin_and_eval.py` (`30/30` PASS) |
| **Eval-Key Upload Overhead** | ~100+ MB (`mk.bin` + `rk.bin`) | **0 MB** (Keyless Depth-1 CKKS) | `keygen.cpp` + `server.cpp` |
| **Secret-Key Isolation** | Policy promise only | Hard `exit 1` if `sk.bin` in `server_home` | `run_test.sh` negative test |
| **Multi-Tenant Reuse (Fog V2)** | 1-off custom script | `>= 2` employers on 1 published model | `employer_a`, `employer_b`, `remediated` |

## 3. Solution Overview
FlareBeam™ is **Confidential Benchmark Intelligence as a Service** built on **Niobium Fog™ (Shape 1 FHE)**:
1. **Employer (Client):** Holds `sk.bin` locally, enforces `$20k–$1,000k` bounds, encrypts 6 job families × 2 cohorts into 6 ciphertexts (`[A, B, A-B]` in $k).
2. **Niobium Fog™ (Server):** Holds proprietary benchmarks `B_i` and risk weights `w_i`, computes Keyless Depth-1 CKKS on ciphertext (`0 MB` eval keys), compresses to 1 tower, returns `ct_result.bin`.
3. **Stateful Remediation Loop:** Employer decrypts 3 aggregate scores (`Score_A`, `Score_B`, `Gap_Delta`) + `GREEN/YELLOW/RED` band, simulates a `+$6k` equity adjustment under encryption, and re-runs on Fog to verify `RED → GREEN`.

## 4. Functional Requirements (Testable)
- **FR-1 (Client Key Custody & Bounds):** `flairbeam_keygen` generates `cc.bin`, `pk.bin`, `sk.bin` (`N=65536`, Depth 1). `flairbeam_encrypt` rejects salaries outside `$20k–$1,000k`.
- **FR-2 (Server Secret-Key Refusal):** `flairbeam_server` aborts immediately (`exit 1`) if `sk.bin` exists in `server_home`.
- **FR-3 (Keyless Depth-1 Circuit):** `run_circuit()` executes `EvalMult(ct, pt)` + `EvalAdd` + `Compress(acc, 1)` identically across `--cpu`, `--sim`, `--sim-full`, and `--target=FOG`.
- **FR-4 (Two-Process HTTP Boundary):** `demo/fog_server_http.py` and `demo/employer_client_http.py` exchange only base64 ciphertext bytes and log byte counts only.
- **FR-5 (5-View Stateful SaaS UI):** `web/index.html` provides Story, Employer Audit + Wire Inspector + Remediation Loop, Fog V2 Provider Multi-Tenant Ledger, Eval/Twin Proof, and Companion Deck (`/deck`).
- **FR-6 (Plaintext Twin Gate):** `design/verify_run.py` confirms decrypted FHE outputs match `faithful_twin_eval` within `1e-5` with `0` band flips.

## 5. Scope Boundaries
- **In Scope:** 6 job families × 2 cohorts, Keyless Depth-1 CKKS, 2 employers + remediation run, 30-case eval, 5-view UI + 5-slide `deck.html`.
- **Out of Scope (Non-Goals):** User auth/DB, individual employee PII rows, rotations/bootstrapping, legal-compliance certification claims (framed strictly as a *compensation-risk screening indicator*).

## 6. Risks & Mitigations
- **VM SSH Gate:** Requires 1-time `ssh-copy-id` password entry (`ULqYmeG26TpMJwX!`). *Mitigation:* Local 30-case twin, C++ source, HTTP boundary, and FastAPI UI are 100% ready; `.\vm.cmd` runs immediately once authorized.
- **Chosen-Input Model Extraction:** FHE protects weights per query, not against unlimited adaptive queries. *Mitigation:* Documented honestly in `THREAT_MODEL.md` & UI View 4 with one-shot audit quota mitigation.
