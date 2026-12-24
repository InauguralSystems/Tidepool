#!/usr/bin/env bash
# One labelled picture of any moments of the game, drawn for real and without a
# display. The moments are in tools/moments.eigs.
#
#   tools/moments.sh <eigenscript> <out.png> [name ...]
#     env: SIZE=1024x640  the window    ACROSS=4  pictures in a row
#          TILE=512       their width; 0 keeps them whole
#
# With one name the picture is that moment, whole. Needs Xvfb and python3-PIL.
set -euo pipefail
EIG="${1:?eigenscript binary}"
OUT="${2:?output .png}"
shift 2
cd "$(dirname "$0")/.."
command -v Xvfb >/dev/null || { echo "PREREQ MISSING: display tooling (Xvfb)" >&2; exit 2; }
python3 -c 'from PIL import Image' 2>/dev/null || { echo "PREREQ MISSING: python3-PIL" >&2; exit 2; }
SIZE="${SIZE:-1024x640}"
tmp="$(mktemp -d)"
trap 'kill ${XPID:-} 2>/dev/null || true; rm -rf "$tmp"' EXIT
mkfifo "$tmp/display"
mkdir "$tmp/frames"
Xvfb -displayfd 3 -screen 0 "${SIZE}x24" 3>"$tmp/display" >"$tmp/xvfb.log" 2>&1 &
XPID=$!
read -r -t 15 display <"$tmp/display" || { echo "moments: Xvfb did not start" >&2; cat "$tmp/xvfb.log" >&2; exit 1; }
DISPLAY=":$display" SDL_AUDIODRIVER=dummy SDL_RENDER_SCALE_QUALITY=1 EIGS_GFX_DUMP="$tmp/frames" \
    "$EIG" tools/moments_draw.eigs "$SIZE" "$@"
python3 - "$tmp/frames" "$OUT" "${ACROSS:-4}" "${TILE:-512}" <<'PY'
import os, sys
from PIL import Image, ImageDraw
folder, out, across, tile = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
paths = sorted((os.path.join(folder, f) for f in os.listdir(folder)), key=os.path.getmtime)
frames = [(os.path.basename(p)[:-4], Image.open(p).convert("RGB")) for p in paths]
if len(frames) == 1:
    frames[0][1].save(out)
else:
    w, h = frames[0][1].size
    if tile:
        w, h = tile, round(h * tile / w)
    rows = (len(frames) + across - 1) // across
    sheet = Image.new("RGB", (across * (w + 6) + 6, rows * (h + 24) + 6), (10, 14, 20))
    pen = ImageDraw.Draw(sheet)
    for i, (name, frame) in enumerate(frames):
        x, y = 6 + i % across * (w + 6), 6 + i // across * (h + 24)
        pen.text((x + 4, y + 3), name, fill=(200, 230, 230))
        sheet.paste(frame.resize((w, h), Image.LANCZOS), (x, y + 18))
    sheet.save(out)
print(f"moments: {len(frames)} in {out}")
PY
