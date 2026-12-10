#!/usr/bin/env python3
"""
Verify decrypted FHE output against the Faithful Twin and audit server_home for zero secret leakage.
"""
import argparse
import json
from pathlib import Path
from twin_and_eval import load_model, faithful_twin_eval, classify_band


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--employer", required=True, help="Path to employer JSON")
    ap.add_argument("--decrypted", required=True, help="Path to decrypted JSON")
    ap.add_argument("--server-home", required=True, help="Path to server_home directory")
    ap.add_argument("--tol", type=float, default=1e-5)
    args = ap.parse_args()

    model = load_model()
    with open(args.employer, "r", encoding="utf-8") as f:
        emp = json.load(f)
    with open(args.decrypted, "r", encoding="utf-8") as f:
        dec = json.load(f)

    twin = faithful_twin_eval(model, emp["families"])
    err_a = abs(dec["score_a"] - twin["score_a"])
    err_b = abs(dec["score_b"] - twin["score_b"])
    err_g = abs(dec["gap_delta"] - twin["gap_delta"])
    max_err = max(err_a, err_b, err_g)
    dec_band = classify_band(dec["gap_delta"])
    flip = dec_band != twin["band"]

    server_dir = Path(args.server_home)
    sk_absent = not (server_dir / "sk.bin").exists()
    emp_absent = not any(server_dir.glob("employer*.json"))

    ok = (max_err < args.tol) and (not flip) and sk_absent and emp_absent
    print(f"PLAINTEXT TWIN: {'MATCH' if ok else 'MISMATCH'} | max_err={max_err:.3e} | band={dec_band} (twin={twin['band']}) | sk_absent={sk_absent}")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
