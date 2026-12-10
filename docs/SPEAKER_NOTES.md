# FlairBeamâ„¢ â€” 3-Minute Stage Script (Click-by-Click + Stickers)

**Total Time:** 3:00 Â· **Start on:** `http://127.0.0.1:8001/` (Overview) Â· **Second Tab:** `http://127.0.0.1:8001/deck` (Slide 5)

---

### 0:00â€“0:20 Â· PAGE: `/` (Overview)
- **Sticker:** `[ âš–ï¸ WA EQUAL PAY DEADLOCK ]`
- **Action:** Point to the animated 3-step envelope flow on the right.
- **Say:** *"Every company over 100 people faces pay-transparency laws. Legal won't upload employee salaries to a third-party cloud, and benchmark providers won't give away their proprietary salary tables. **FlairBeamâ„¢** breaks that deadlock on **Niobium Fogâ„¢**â€”you prove your pay is fair without ever showing your payroll."*

### 0:20â€“0:45 Â· PAGE: `/audit` (Step 1)
- **Action:** Click **`Start Private Pay Audit â†’`** â†’ Click **`Sarah at Acme Tech`**.
- **Sticker:** `[ ðŸ” CLIENT VAULT Â· sk.bin LOCAL ]`
- **Say:** *"Meet Sarah, VP of People at Acme Tech. Her secret key `sk.bin` never leaves her laptop. We seal 12 cohort salaries in **OpenFHE C++ CKKS** at `N=65,536`."*

### 0:45â€“1:15 Â· PAGE: `/audit` (Step 2)
- **Action:** Click **`Seal & Dispatch to Niobium Fogâ„¢ â†’`**. Point to the Wire Inspector log.
- **Sticker:** `[ âš¡ 0 MB EVAL KEYS Â· BLIND COMPUTE ]`
- **Say:** *"Our **Keyless Depth-1** circuit needs **0 MB of evaluation keys**â€”no rotation or relinearization keys. Six sealed ciphertexts hit Niobiumâ€™s `dal1-fog-lb-01` FPGA, which sees zero bytes of plaintext."*

### 1:15â€“1:55 Â· PAGE: `/audit` (Step 3 â€” Remediation Loop)
- **Action:** Point to the **`RED`** gauge (`5.63%`) and **`âœ“ PLAINTEXT TWIN: MATCH`**. Drag the Remediation slider to **`+$6k`** â†’ Click **`Re-Audit Remediation on Fog â†’`**.
- **Sticker:** `[ ðŸŸ¢ RED â†’ GREEN UNDER ENCRYPTION ]`
- **Say:** *"Sarah decrypts **RED (-5.63% gap)**â€”exact match to the plaintext twin. She tests a **+$6k** equity adjustment under encryption, re-runs on Fog, and flips **RED â†’ GREEN**."*

### 1:55â€“2:25 Â· PAGE: `/provider` (Provider Studio)
- **Action:** Click **`Provider Studio`** in the top nav â†’ Point to the Ledger â†’ Click **`Run Planted Secret-Key Attack Test`**.
- **Sticker:** `[ ðŸ¢ FOG V2 Â· PUBLISH ONCE, SERVE MANY ]`
- **Say:** *"On **Fog V2**, one published model serves Acme Tech and Cascade Health with **0 bytes plaintext exposed**â€”and `flairbeam_server` aborts (`exit 1`) if `sk.bin` ever touches it."*

### 2:25â€“3:00 Â· PAGE: `/proof` â†’ `/deck` (Slide 5)
- **Action:** Click **`Cryptographic Proof`** in the top nav â†’ Switch to `/deck` Slide 5.
- **Sticker:** `[ ðŸš€ B2B2B Â· BENCHMARK INTELLIGENCE ]`
- **Say:** *"30/30 eval cases, 0 band flips, `2.5e-6` error. **FlairBeamâ„¢** turns confidential computing into **Confidential Benchmark Intelligence as a Service**â€”across HR, insurance, banking, and healthcare. Thank you!"*
