# FlareBeam™ — Solution Brief & Judge-Fit Playbook
*Authored using `pm-skills/develop-solution-brief` · Tailored to Niobium Fog™ Rubric & 4 Judges*

## Problem Recap
Employers need independent compensation-risk benchmarking for WA EPOA / CA / NY / EU compliance, but won't expose raw payroll to a cloud vendor—and benchmark providers won't ship proprietary salary tables to client browsers.

## Proposed Solution
**FlareBeam™** is **Confidential Benchmark Intelligence as a Service** on **Niobium Fog™**: the employer encrypts 12 cohort values locally (`sk.bin` never leaves the client), while the Fog computes risk scores on ciphertext against the provider's private benchmarks and returns one compressed ciphertext.

## How FlareBeam™ Maps to What Judges Score
1. **Real-World Value (#1 Weight):** Solves a budgeted, regulated enterprise pain point (pay-equity risk) with a repeatable B2B SaaS model.
2. **Novelty (#2 Weight):** Passes the **Two-Sided Secret Test** (defeating *"why not browser JS?"*) + **Keyless Depth-1 CKKS** (`0 MB` eval-key upload) + live **Remediation What-If Loop** (`RED → GREEN`).
3. **Runs on the Fog (#3 Weight):** OpenFHE C++ 4-program split (`N=65536`), `--cpu` / `--sim` / `--sim-full` / `--target=FOG`, plus `Plaintext Twin: MATCH` (`30/30` cases, `0` flips).
4. **Privacy Model (#4 Weight):** Two-process HTTP boundary, planted-`sk.bin` refusal test (`exit 1`), and honest disclosure of chosen-input output leakage.

## Judge-by-Judge Personalization Matrix
| Judge | What They Care About | Where FlareBeam™ Delivers It |
|---|---|---|
| **David Cantu** *(Redapt CMO)* | Enterprise trust, regulated workloads, managed infra | Framed as enterprise confidential-compute plumbing bringing regulated payroll to cloud; Redapt-ready sovereign deployment story. |
| **Jared Wray** *(Hyphen AI CEO)* | Developer UX, unmistakable client/server boundary | Split-screen **Wire Inspector** (`sk.bin ABSENT`, ciphertext byte counts only) + Stage 8 two-process HTTP boundary + planted-`sk.bin` attack button. |
| **Rob Eldridge** *(Tapas Capital VC)* | High-ACV B2B wedge, category creation, repeatability | **Confidential Benchmark Intelligence as a Service** (Slide 5): publish once, bill 1,000 enterprises across HR, Insurance, Banking, Healthcare. |
| **John Barrus** *(Niobium CPO)* | FHEanna discipline, perf/wall-time truth, **Fog V2** | `0 MB` eval-key upload (Keyless Depth-1), `30/30` twin match (`< 2.7e-6`), and **View 3 Fog V2 Multi-Tenant Ledger** ("publish once, serve many"). |

## Trade-Offs & Next Steps
- **Explicit Trade-Off:** Linear depth-1 weighted deviation screening indicator (not nonlinear ML or legal determination) to guarantee sub-second Fog wall time and `0` band flips.
- **Immediate Next Step:** Run 1-line SSH key install → `.\vm.cmd "cmake -S . -B build && cmake --build build -j"` → `.\vm.cmd "./run_test.sh"` for live Fog FPGA timings.
