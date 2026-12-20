#!/bin/sh
# 165-753-palika-citizen-service-brain — afnai .sh, yo project matra run garchha
cd "$(dirname "$0")" || exit 1
exec python3 "165-753-palika-citizen-service-brain.py" "$@"
