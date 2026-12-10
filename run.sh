#!/usr/bin/env bash
set -euo pipefail
MODE_DEFAULT=local
MODE=""
HELP=0
while [ $# -gt 0 ]; do
    case "$1" in
        --container) MODE=container; shift ;;
        --local)     MODE=local; shift ;;
        -h|--help)   HELP=1; shift ;;
        *) break ;;
    esac
done
if [ -z "$MODE" ]; then
    [ -n "${NIOBIUM_CLIENT_DIR:-}" ] && MODE=local || MODE="$MODE_DEFAULT"
fi
if [ "$HELP" = 1 ] || [ $# -eq 0 ]; then
    echo "Usage: ./run.sh [--container|--local] \"<command>\" (active: $MODE)"
    exit 0
fi
exec bash -c "$*"
