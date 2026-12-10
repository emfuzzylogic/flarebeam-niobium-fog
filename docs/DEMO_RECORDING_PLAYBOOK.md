# FlairBeamâ„¢ â€” 3-Minute Demo & Video Recording Playbook

## 1. Business Model Framing: B2B2B ("Confidential Benchmark Intelligence as a Service")
- **Who buys:** Benchmark & HR-intelligence providers (Mercer, Radford/Aon, Pave) **publish once** on **Niobium Fog V2** (`flairbeam-v1.0`), and **sell zero-exposure audits** to hundreds of mid-market/enterprise employers (CHROs & General Counsels).
- **Why VCs (Rob Eldridge) & Redapt (David Cantu) care:** High-ACV repeatable B2B infrastructure that unlocks regulated payroll/healthcare/finance workloads that legally couldn't touch the cloud before.

## 2. Recording Setup (2 Minutes Before Recording)
1. **Tool:** Windows Snipping Tool (`Win + Shift + R` â†’ Video) or OBS Studio at `1920Ã—1080` (`1280Ã—720` browser window, `100%` zoom, bookmarks bar hidden).
2. **Starting Tab:** Open `http://127.0.0.1:8001/` (Overview) and `http://127.0.0.1:8001/deck` in a second tab.

## 3. Second-by-Second Walkthrough & Niobium Tech Stack Narration
| Time | Screen / Click | What to Say (Business + Niobium Tech Stack) |
|---|---|---|
| **0:00â€“0:25** | `/` (Overview) | *"Employers won't upload payroll; benchmark providers won't ship their secret salary tables. FlairBeamâ„¢ solves this stalemate on **Niobium Fogâ„¢**."* |
| **0:25â€“0:55** | Click **Start Private Pay Audit â†’** (`/audit`) â†’ Click **Sarah at Acme Tech** | *"Meet Sarah, VP of People facing a WA Equal Pay audit. Her secret key `sk.bin` stays local. We encrypt 12 cohort values using **OpenFHE C++ CKKS** at ring dimension **N=65,536**."* |
| **0:55â€“1:25** | Click **Seal & Dispatch to Niobium Fogâ„¢ â†’** (Step 2) | *"Our **Keyless Depth-1** circuit uses **0 MB of evaluation keys**â€”no rotation or relinearization keysâ€”so only 6 sealed ciphertexts hit Niobium's `dal1-fog-lb-01` FPGA."* |
| **1:25â€“1:55** | Step 3 Report â†’ Slide Remediation to **+$6k** â†’ Click **Re-Audit Remediation on Fog â†’** | *"Sarah decrypts **RED (-5.63% gap)**, **Plaintext Twin: MATCH**. She simulates a **+$6k** equity adjustment under encryptionâ€”and flips **RED â†’ GREEN** with a **Privileged GC Memo**."* |
| **1:55â€“2:25** | Click **Provider Studio** (`/provider`) â†’ Click **Run Planted Secret-Key Attack Test** | *"On **Fog V2**, one published model serves Acme Tech and Cascade Health with **0 bytes plaintext exposed**â€”and `flairbeam_server` aborts (`exit 1`) if `sk.bin` ever touches it."* |
| **2:25â€“3:00** | Click **Cryptographic Proof** (`/proof`) â†’ `/deck` Slide 5 | *"30/30 eval cases, 0 band flips, `2.5e-6` error. **FlairBeamâ„¢** turns confidential computing into repeatable B2B2B intelligence."* |
