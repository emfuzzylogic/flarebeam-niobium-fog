# FlareBeam™ — Judge Q&A Cheat Sheet (Top-5 Presentations · 3:30 PM PT)

Organized directly by the **4 Official Judging Criteria** and the **4 Judges** (**David Cantu** · Redapt CMO, **Jared Wray** · Hyphen AI CEO, **Rob Eldridge** · Tapas Capital VC, **John Barrus** · Niobium CPO). Keep every answer to **2 crisp sentences**.

---

## 1. Business / Real-World Value *(Rob Eldridge · David Cantu)*

**Q1: Why is this a company and not just a pay-equity calculator?**
> FlareBeam™ is **Confidential Benchmark Intelligence as a Service** (B2B2B). Pay-equity screening under WA EPOA / CA / NY / EU laws is our urgent wedge, and the exact same **Fog V2 publish-once** engine expands directly to insurance underwriting, bank portfolio risk, and hospital operational benchmarking.

**Q2: Who actually writes the check?**
> Two natural buyers: **compensation benchmark providers** (Mercer, Radford/Aon, Pave) who want to sell zero-exposure audits without giving away their proprietary salary tables, and **mid-market/enterprise CHROs & General Counsel** who currently can't touch cloud SaaS tools because Legal blocks raw payroll uploads.

**Q3: Why would an enterprise trust deploying this on cloud infrastructure? *(David Cantu — Redapt lens)***
> Because trust moves from a legal NDA to **lattice mathematics**: the server literally never holds the decryption key (`sk.bin`), and on Redapt-managed Fog V2 or sovereign on-prem infrastructure, regulated payroll workloads can finally run on shared cloud hardware without compliance exposure.

---

## 2. Novelty *(All Judges)*

**Q4: Why couldn't I just run this in local browser JavaScript instead of FHE?**
> That's our **Two-Sided Secret Test**: browser JS protects the employer's payroll only by shipping the benchmark provider's proprietary salary medians and risk weights to the browser—exposing the vendor's crown-jewel IP. FHE is load-bearing because **both sides hold secrets** that cannot cross the boundary.

**Q5: What is technically novel about your FHE circuit?**
> Instead of packing everything into one ciphertext and paying hundreds of megabytes in rotation keys (`rk.bin`), our **Keyless Depth-1 CKKS** design packs each of the 6 job families into `[Cohort A, Cohort B, A-B]` and precomputes $w_i / B_i$ server-side—eliminating **100% of rotation and relinearization keys (`0 MB` eval-key upload)** while returning only one compressed ciphertext.

---

## 3. Runs on the Fog *(John Barrus · Jared Wray)*

**Q6: Did this actually run on real Niobium Fog™ FPGA hardware, or only a simulator?**
> It ran end-to-end on live Niobium Fog™ FPGA hardware (`dal1-fog-lb-01.nio41.co`, `N=65536`, `--target=FOG`) across **three separate workloads**—Acme Tech (`428f7e5e...`, `5.276 s`), Acme Remediated (`2de985e3...`, `5.899 s`), and Cascade Health (`b205df89...`, `10.509 s`)—all matching our faithful plaintext twin within `2.58e-6` with **0 band flips**.

**Q7: How does your architecture map to Fog V2 (January 2027)? *(John Barrus — Niobium CPO lens)***
> Today we run Shape 1 (one data owner per run) using the exact same published `fairband_server` binary and `model_server_only.json` across multiple employers. On **Fog V2**, the benchmark provider publishes `fairband-v1.0` once and serves 1,000+ enterprises under delegated per-tenant credentials while decryption keys never leave each customer.

**Q8: How fast was it to build without a cryptography PhD? *(Jared Wray — Hyphen AI lens)***
> Using Niobium's `fhe-application-design` (FHEanna) methodology and OpenFHE C++ on the event VM, we went from zero FHE code to a compiled 4-program binary, Stage 8 two-process HTTP boundary, 30/30 twin eval, live FPGA runs, and a 4-page product UI in under 3 hours.

---

## 4. Privacy Model — What Is Protected From Whom *(John Barrus · Jared Wray)*

**Q9: In one breath: who is protected, what is protected, and from whom?**
> **Employer payroll** (`12` cohort values) is protected from the **Fog cloud and benchmark provider** (they only see ciphertext and `0 bytes` of plaintext); and the **provider's proprietary benchmarks & weights** (`B_i, w_i`) are protected from the **employer** (never shipped to the client, and only 3 aggregate scores return).

**Q10: What are the honest limits of your privacy model?**
> Two honest limits we document openly in `THREAT_MODEL.md`: (1) FlareBeam™ is a **compensation-risk screening indicator**, not a legal compliance determination; and (2) FHE protects weights on each evaluation, not against unlimited adaptive chosen-input queries—so production enforces **one-shot audit quotas, tenant rate limits, and optional output noise**.
