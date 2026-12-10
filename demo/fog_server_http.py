#!/usr/bin/env python3
"""
Stage 8 Gating Two-Process HTTP Server (Benchmark Provider / Fog Boundary).
Logs ONLY ciphertext byte counts; refuses to start if sk.bin exists in server_home.
"""
import argparse
import base64
import json
import subprocess
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path


class FogHandler(BaseHTTPRequestHandler):
    server_home: Path = None
    server_bin: Path = None
    mode_flags: list[str] = []

    def do_POST(self):
        if self.path != "/compute":
            self.send_error(404)
            return
        if (self.server_home / "sk.bin").exists():
            self.send_error(500, "FATAL: sk.bin present in server_home")
            return

        length = int(self.headers.get("Content-Length", "0"))
        body = json.loads(self.rfile.read(length).decode("utf-8"))

        # Write only cc.bin and 6 ciphertexts (no sk.bin, no plaintext)
        cc_bytes = base64.b64decode(body["cc_b64"])
        (self.server_home / "cc.bin").write_bytes(cc_bytes)
        total_in_bytes = len(cc_bytes)
        for i, ct_b64 in enumerate(body["ct_fam_b64"]):
            raw = base64.b64decode(ct_b64)
            (self.server_home / f"ct_fam_{i}.bin").write_bytes(raw)
            total_in_bytes += len(raw)

        print(f"[FOG-HTTP-SERVER] received {total_in_bytes} bytes of ciphertext + context (0 bytes plaintext, 0 bytes sk.bin)")
        cmd = [str(self.server_bin), str(self.server_home)] + self.mode_flags
        subprocess.run(cmd, check=True)

        out_bytes = (self.server_home / "ct_result.bin").read_bytes()
        print(f"[FOG-HTTP-SERVER] returning {len(out_bytes)} bytes of encrypted result")
        resp = json.dumps({"ct_result_b64": base64.b64encode(out_bytes).decode("ascii")}).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(resp)

    def log_message(self, fmt, *args):
        return


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--server-home", required=True)
    ap.add_argument("--server-bin", required=True)
    ap.add_argument("--port", type=int, default=8090)
    ap.add_argument("--cpu", action="store_true")
    args = ap.parse_args()

    sh = Path(args.server_home)
    if (sh / "sk.bin").exists():
        raise SystemExit("[FATAL] sk.bin found in server_home")

    FogHandler.server_home = sh
    FogHandler.server_bin = Path(args.server_bin)
    FogHandler.mode_flags = ["--cpu"] if args.cpu else ["--sim", "--hollow"]
    print(f"[FOG-HTTP-SERVER] listening on 127.0.0.1:{args.port} (server_home={sh})")
    HTTPServer(("127.0.0.1", args.port), FogHandler).serve_forever()


if __name__ == "__main__":
    main()
