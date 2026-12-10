# FlareBeam™ — Verification Results (Live Niobium Fog™ FPGA)

## How We Know It Passes (Plain Language)
1. **The Answer Key:** Our ground-truth Python reference computes exact compensation-risk scores over 30 synthetic test cases (including boundary traps and out-of-bounds rejections).
2. **The Faithful Twin:** Our quantized CKKS twin reproduces all `30/30` cases with **0 risk-band flips** and `max_abs_err = 2.671e-6` (`< 1e-5` gate).
3. **Live Niobium Fog™ FPGA Execution:** All 3 demo workloads (`employer_a`, `employer_a_remediated`, `employer_b`) ran end-to-end on Niobium’s `dal1-fog-lb-01.nio41.co` FPGA hardware (`N=65536`, `Depth=1`, `0 MB` eval keys) and matched the faithful twin within `2.584e-6` with `0` band flips and `sk_absent=True`.

## Live Niobium Fog™ FPGA Runs (`--target=FOG`)
| Employer Dataset | Fog Job ID | Decrypted `gap_delta` | Band | Plaintext Twin | Wall Time |
|---|---|---|---|---|---|
| `employer_a` (Acme Tech) | `428f7e5e-c2d9-4f89-8aee-e4029d1ccc0d` | `+0.056310` | `RED` | `MATCH (2.507e-6)` | `5.276 s` |
| `employer_a_remediated` | `2de985e3-ec5a-462c-a09b-82e2e003db76` | `+0.010313` | `GREEN` | `MATCH (2.507e-6)` | `5.899 s` |
| `employer_b` (Cascade Health) | `b205df89-38ed-42fe-9a02-cfd1a319aaf5` | `+0.006614` | `GREEN` | `MATCH (2.584e-6)` | `10.509 s` |

## Local Modes & 30-Case Eval Summary
- **`--cpu` (`employer_a`):** `0.507 s` | `MATCH (2.507e-6)` | planted `sk.bin` refused
- **`--sim` (hollow, `employer_a`):** `0.678 s` (`0.03 s` `fhetch_sim` replay, `129` instructions, `21.00 MiB` peak) | `MATCH (2.507e-6)`
- **`--sim-full` (real math, `employer_a`):** `0.753 s` (`127` instructions) | `MATCH (2.507e-6)`
- **30-Case Eval Sweep (`design/twin_and_eval.py`):** `30 / 30 PASS` | `0` band flips | `max_abs_err = 2.671e-06`
