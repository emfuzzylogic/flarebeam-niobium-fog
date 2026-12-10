#!/usr/bin/env python3
"""
FlareBeam™ Ground-Truth Plaintext Reference, Faithful CKKS Twin, and 30-Case Eval Suite.
"""
import json
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "data" / "model_server_only.json"
RESULTS_PATH = ROOT / "results" / "eval_suite.json"

MIN_SALARY_K = 20.0
MAX_SALARY_K = 1000.0


def load_model():
    with open(MODEL_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def classify_band(gap_delta: float) -> str:
    ag = abs(gap_delta)
    if ag < 0.02:
        return "GREEN"
    if ag < 0.04:
        return "YELLOW"
    return "RED"


def check_bounds(families) -> tuple[bool, str]:
    for fam in families:
        for key in ("cohort_a_k", "cohort_b_k"):
            val = float(fam[key])
            if not (MIN_SALARY_K <= val <= MAX_SALARY_K):
                return False, f"Out-of-bounds {fam['name']}.{key}={val}k (allowed {MIN_SALARY_K}..{MAX_SALARY_K}k)"
    return True, "OK"


def reference_eval(model, families) -> dict:
    score_a = 0.0
    score_b = 0.0
    for m, f in zip(model["families"], families):
        b = float(m["benchmark_k"])
        w = float(m["weight"])
        score_a += w * (float(f["cohort_a_k"]) / b - 1.0)
        score_b += w * (float(f["cohort_b_k"]) / b - 1.0)
    gap = score_a - score_b
    return {
        "score_a": score_a,
        "score_b": score_b,
        "gap_delta": gap,
        "band": classify_band(gap),
    }


def quantize_ckks(val: float, bits: int = 25) -> float:
    scale = float(1 << bits)
    return round(val * scale) / scale


def faithful_twin_eval(model, families) -> dict:
    """Models the exact keyless Depth-1 CKKS circuit with 25-bit fixed-point quantization."""
    acc_a = 0.0
    acc_b = 0.0
    acc_g = 0.0
    for m, f in zip(model["families"], families):
        s = quantize_ckks(float(m["weight"]) / float(m["benchmark_k"]), 25)
        xa = quantize_ckks(float(f["cohort_a_k"]), 25)
        xb = quantize_ckks(float(f["cohort_b_k"]), 25)
        xg = quantize_ckks(xa - xb, 25)
        acc_a += quantize_ckks(xa * s, 25)
        acc_b += quantize_ckks(xb * s, 25)
        acc_g += quantize_ckks(xg * s, 25)
    score_a = acc_a - 1.0
    score_b = acc_b - 1.0
    gap = acc_g
    return {
        "score_a": score_a,
        "score_b": score_b,
        "gap_delta": gap,
        "band": classify_band(gap),
    }


def build_30_cases(model):
    rng = random.Random(20261210)
    cases = []

    # 1-3: Named demo datasets
    for idx, fname in enumerate(["employer_a.json", "employer_a_remediated.json", "employer_b.json"], 1):
        with open(ROOT / "data" / fname, "r", encoding="utf-8") as f:
            d = json.load(f)
        cases.append({"case_id": f"DEMO-{idx:02d}", "label": d["employer_name"], "families": d["families"], "expect_oob": False})

    # 4-11: GREEN parity cases
    for i in range(8):
        fams = []
        for m in model["families"]:
            base = m["benchmark_k"] * rng.uniform(0.95, 1.08)
            fams.append({"name": m["name"], "cohort_a_k": round(base, 2), "cohort_b_k": round(base * rng.uniform(0.985, 1.01), 2)})
        cases.append({"case_id": f"GREEN-{i+1:02d}", "label": f"Parity Cohort {i+1}", "families": fams, "expect_oob": False})

    # 12-19: YELLOW boundary trap cases (2.1% - 3.8% gap)
    for i in range(8):
        fams = []
        gap_pct = rng.uniform(0.022, 0.037)
        for m in model["families"]:
            base = m["benchmark_k"] * rng.uniform(0.96, 1.05)
            fams.append({"name": m["name"], "cohort_a_k": round(base, 2), "cohort_b_k": round(base * (1.0 - gap_pct), 2)})
        cases.append({"case_id": f"YELLOW-{i+1:02d}", "label": f"Boundary Trap {i+1}", "families": fams, "expect_oob": False})

    # 20-27: RED severe equity gap cases (4.5% - 12% gap)
    for i in range(8):
        fams = []
        gap_pct = rng.uniform(0.045, 0.12)
        for m in model["families"]:
            base = m["benchmark_k"] * rng.uniform(0.92, 1.04)
            fams.append({"name": m["name"], "cohort_a_k": round(base, 2), "cohort_b_k": round(base * (1.0 - gap_pct), 2)})
        cases.append({"case_id": f"RED-{i+1:02d}", "label": f"Severe Gap {i+1}", "families": fams, "expect_oob": False})

    # 28-30: Out-of-bounds rejection tests
    for i, bad_val in enumerate([10.0, 1250.0, -5.0], 1):
        fams = [{"name": m["name"], "cohort_a_k": m["benchmark_k"], "cohort_b_k": m["benchmark_k"]} for m in model["families"]]
        fams[0]["cohort_b_k"] = bad_val
        cases.append({"case_id": f"OOB-{i:02d}", "label": f"Bounds Reject ({bad_val}k)", "families": fams, "expect_oob": True})

    return cases


def main():
    model = load_model()
    cases = build_30_cases(model)
    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)

    results = []
    passed = 0
    band_flips = 0
    max_err = 0.0

    for c in cases:
        ok, msg = check_bounds(c["families"])
        if c["expect_oob"]:
            case_pass = not ok
            if case_pass:
                passed += 1
            results.append({
                "case_id": c["case_id"],
                "label": c["label"],
                "status": "PASS" if case_pass else "FAIL",
                "bounds_ok": ok,
                "note": msg,
            })
            continue

        if not ok:
            results.append({"case_id": c["case_id"], "label": c["label"], "status": "FAIL", "note": msg})
            continue

        ref = reference_eval(model, c["families"])
        twin = faithful_twin_eval(model, c["families"])
        err = max(
            abs(ref["score_a"] - twin["score_a"]),
            abs(ref["score_b"] - twin["score_b"]),
            abs(ref["gap_delta"] - twin["gap_delta"]),
        )
        max_err = max(max_err, err)
        flip = ref["band"] != twin["band"]
        if flip:
            band_flips += 1
        case_pass = (err < 1e-5) and (not flip)
        if case_pass:
            passed += 1

        results.append({
            "case_id": c["case_id"],
            "label": c["label"],
            "status": "PASS" if case_pass else "FAIL",
            "ref_score_a": round(ref["score_a"], 6),
            "ref_score_b": round(ref["score_b"], 6),
            "ref_gap": round(ref["gap_delta"], 6),
            "twin_gap": round(twin["gap_delta"], 6),
            "abs_err": err,
            "band": twin["band"],
            "band_flip": flip,
        })

    summary = {
        "total_cases": len(cases),
        "passed": passed,
        "band_flips": band_flips,
        "max_abs_err": max_err,
        "all_pass": passed == len(cases) and band_flips == 0,
        "cases": results,
    }
    with open(RESULTS_PATH, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print(f"FlareBeam 30-Case Eval: {passed}/{len(cases)} PASS | band_flips={band_flips} | max_abs_err={max_err:.3e}")
    if not summary["all_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
