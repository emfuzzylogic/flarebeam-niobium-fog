#!/usr/bin/env python3
"""
Stage 8 Gating Two-Process HTTP Client (Employer Trusted Environment).
Holds sk.bin locally, encrypts 6 job families, sends only ciphertexts over HTTP, decrypts locally.
"""
import argparse
import base64
import json
import subprocess
import urllib.request
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--client-home", required=True)
    ap.add_argument("--build-dir", required=True)
    ap.add_argument("--employer", required=True)
    ap.add_argument("--server-url", default="http://127.0.0.1:8090/compute")
    args = ap.parse_args()

    ch = Path(args.client_home)
    bd = Path(args.build_dir)
    subprocess.run([str(bd / "flairbeam_keygen"), str(ch)], check=True)
    subprocess.run([str(bd / "flairbeam_encrypt"), str(ch), args.employer], check=True)

    payload = {
        "cc_b64": base64.b64encode((ch / "cc.bin").read_bytes()).decode("ascii"),
        "ct_fam_b64": [
            base64.b64encode((ch / f"ct_fam_{i}.bin").read_bytes()).decode("ascii")
            for i in range(6)
        ],
    }
    req = urllib.request.Request(
        args.server_url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        res = json.loads(resp.read().decode("utf-8"))

    ct_res = ch / "ct_result.bin"
    ct_res.write_bytes(base64.b64decode(res["ct_result_b64"]))
    out_json = ch / "decrypted.json"
    subprocess.run([str(bd / "flairbeam_decrypt"), str(ch), str(ct_res), str(out_json)], check=True)


if __name__ == "__main__":
    main()
