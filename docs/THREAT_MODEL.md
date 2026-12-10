# FlareBeam™ — Threat Model & Security Boundary

| Asset | Employer (Client) | Niobium Fog / Server |
|---|---|---|
| Raw compensation (`12` values) | Plaintext (`employer_*.json`) | Ciphertext only (`ct_fam_0..5.bin`) |
| Secret key (`sk.bin`) | Yes (never leaves `client_home`) | **No** (`server` aborts `exit 1` if present) |
| Benchmark medians & weights (`B_i, w_i`) | **No** (never shipped) | Yes (`model_server_only.json`) |
| Final 3 aggregate scores | Decrypts locally | Ciphertext only (`ct_result.bin`) |

## Enforced Controls
1. **Negative Test:** `run_test.sh` plants `sk.bin` in `server_home` and verifies `flairbeam_server` aborts with non-zero exit.
2. **Two-Process HTTP Boundary:** `demo/fog_server_http.py` logs only ciphertext byte counts.
3. **Known Limitation:** Adaptive chosen-input queries could probe linear weights over many runs; production mitigates this via one-shot audit quotas and tenant rate limits.
