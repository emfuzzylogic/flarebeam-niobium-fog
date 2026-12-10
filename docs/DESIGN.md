# FlairBeamâ„¢ â€” FHEanna Stages 0â€“10 Design Record

- **Stage 0 (Build Env):** Event VM `hack-emfan-5d7a9f` (`fog@35.239.90.119`) via `.\vm.cmd`, OpenFHE C++ (`find_package(NiobiumFhetch REQUIRED)`), `MODE_DEFAULT=local`, `--target=FOG`.
- **Stage 1 (Privacy Model):** Shape 1 (One data owner) + Two-Sided Secret Test. Employer holds `sk.bin` + 12 comp inputs; Benchmark Provider holds `model_server_only.json` (`B_i`, `w_i`).
- **Stage 2 (Feasibility):** Depth-1 linear weighted benchmark-deviation formulaâ€”no division, no branching, no rotations, no relinearization.
- **Stage 3 (Reference):** `design/twin_and_eval.py` (`Score_c = sum_i w_i * (x_{c,i}/B_i - 1)`, `Gap = Score_A - Score_B`).
- **Stage 4â€“6 (Scheme, Circuit, Params):** CKKS (`CryptoContextCKKSRNS`), `N=65536`, `Depth=1`, `ScalingModSize=59`, `FirstModSize=60`, `FLEXIBLEAUTO`. Keyless 6-ciphertext packing (`[A, B, A-B]` in $k) with `0 MB` eval-key upload and `cc->Compress(acc, 1)`.
- **Stage 7 (Faithful Twin Gate):** `30/30` cases pass, `0` band flips, `max_abs_err = 2.671e-6`.
- **Stage 8â€“10 (OpenFHE + Two-Process HTTP + Fog):** `app/{keygen,encrypt,server,decrypt}.cpp` sharing `run_circuit()`, `demo/{fog_server_http,employer_client_http}.py`, `run_test.sh`.
