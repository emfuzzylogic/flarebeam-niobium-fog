#!/usr/bin/env bash
# Generated for FlairBeam (Niobium Fog Hackathon)
set -euo pipefail

usage() {
  cat <<'EOF'
run_test.sh â€” FlairBeam: keygen -> encrypt -> server -> decrypt -> twin verify
Usage: ./run_test.sh [--cpu | --sim | --sim-full | -h]
  (no flag)   dispatch to Niobium Fog (default; hollow record, needs Fog API key)
  --cpu       plain-OpenFHE local validation
  --sim       hollow record -> local fhetch_sim replay -> twin compare
  --sim-full  real-math record -> replay + ring-level ciphertext-identity check
Env: FOG_TARGET (default FOG; FUNC_SIM = hardware-free simulator)
     EMPLOYER   (employer_a | employer_a_remediated | employer_b; default employer_a)
EOF
}

MODE="fog"; FLAG=""; SIMFULL=0
case "${1:-}" in
  --cpu) MODE="cpu"; FLAG="--cpu";;
  --sim) MODE="sim"; FLAG="--sim";;
  --sim-full) MODE="sim"; FLAG="--sim"; SIMFULL=1;;
  "")    MODE="fog";;
  -h|--help) usage; exit 0;;
  *) usage; exit 2;;
esac

FOG_TARGET="${FOG_TARGET:-FOG}"
EMPLOYER="${EMPLOYER:-employer_a}"
HOLLOW_FLAG=""
case "$MODE" in
  fog) HOLLOW_FLAG="--hollow";;
  sim) [ "$SIMFULL" = 1 ] || HOLLOW_FLAG="--hollow";;
esac

ROOT="$(cd "$(dirname "$0")" && pwd)"
BUILD="$ROOT/build"
RUN="$ROOT/run_${MODE}_${EMPLOYER}"
[ "$SIMFULL" = 1 ] && RUN="$ROOT/run_sim-full_${EMPLOYER}"
CLIENT="$RUN/client_home"
SERVER="$RUN/server_home"
rm -rf "$RUN" "$ROOT"/flairbeam_server_workload_* "$ROOT"/nbcc_fhetch_replay_source_*
mkdir -p "$CLIENT" "$SERVER" "$ROOT/results"

# 1. Keygen
"$BUILD/flairbeam_keygen" "$CLIENT"

# 2. Provision server_home (NO sk.bin, NO employer plaintext)
cp "$CLIENT/cc.bin" "$SERVER/"
cp "$ROOT/data/model_server_only.json" "$SERVER/"
[ ! -f "$SERVER/sk.bin" ] || { echo "[FATAL] sk.bin in server_home"; exit 1; }

# 3. Negative test: server must refuse to start with sk.bin present
cp "$CLIENT/sk.bin" "$SERVER/sk.bin"
if "$BUILD/flairbeam_server" "$SERVER" $FLAG >/dev/null 2>&1; then
  echo "[FATAL] server started with planted sk.bin"; exit 1
fi
rm -f "$SERVER/sk.bin"
echo "[PASS] Negative test: server refused planted sk.bin"

# 4. Fog API key preflight
if [ "$MODE" = "fog" ] && [ ! -f "$HOME/.fog/credentials" ] && [ -z "${FOG_API_TOKEN:-}" ]; then
  echo "No Fog API key found â€” run 'fog login' or use ./run_test.sh --sim"
  exit 0
fi

# 5. Encrypt -> Server -> Decrypt with wall-time capture
"$BUILD/flairbeam_encrypt" "$CLIENT" "$ROOT/data/${EMPLOYER}.json"
for i in 0 1 2 3 4 5; do
  cp "$CLIENT/ct_fam_${i}.bin" "$SERVER/ct_fam_${i}.bin"
done

T0=$(python3 -c 'import time; print(time.perf_counter())')
if [ "$MODE" = "fog" ]; then
  fog submit "$BUILD/flairbeam_server" "$SERVER" $HOLLOW_FLAG --target="$FOG_TARGET"
else
  "$BUILD/flairbeam_server" "$SERVER" $FLAG $HOLLOW_FLAG
fi
T1=$(python3 -c 'import time; print(time.perf_counter())')
WALL=$(python3 -c "print(round($T1 - $T0, 3))")

cp "$SERVER/ct_result.bin" "$CLIENT/ct_result.bin"
"$BUILD/flairbeam_decrypt" "$CLIENT" "$CLIENT/ct_result.bin" "$RUN/decrypted.json"

# 6. Verify against Faithful Twin
python3 "$ROOT/design/verify_run.py" \
  --employer "$ROOT/data/${EMPLOYER}.json" \
  --decrypted "$RUN/decrypted.json" \
  --server-home "$SERVER"

echo "Run complete: mode=$MODE employer=$EMPLOYER wall_s=$WALL"
