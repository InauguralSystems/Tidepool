#!/usr/bin/env bash
# Real pixels: the colours of a staged moment, then a whole frame of play
# captured from an X server. Reuses screenshot.sh's Xvfb lifecycle; this
# wrapper owns only capability and verdict policy.
set -euo pipefail

EIG="${1:?gfx EigenScript binary}"

if [ ! -x "$EIG" ]; then
    echo "PREREQ MISSING: gfx build ($EIG is not executable)" >&2
    exit 2
fi
for command in Xvfb xwd python3; do
    if ! command -v "$command" >/dev/null 2>&1; then
        echo "PREREQ MISSING: display tooling ($command)" >&2
        exit 2
    fi
done
if ! python3 -c 'from PIL import Image' 2>/dev/null; then
    echo "PREREQ MISSING: pixel inspector (python3-PIL)" >&2
    exit 2
fi

SDL_VIDEODRIVER=dummy SDL_RENDER_DRIVER=software "$EIG" tools/gfx_oracle.eigs

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
tools/screenshot.sh "$EIG" tools/gameplay_shot.eigs "$tmp/frame.png"
python3 tools/check_frame.py "$tmp/frame.png"
