#!/usr/bin/env bash
# Capture a Tidepool frame headless — no display required.
#
# Runs the graphical EigenScript binary under a virtual X server (Xvfb),
# dumps the root window with xwd, and converts it to PNG. Used to generate
# the README screenshot and to iterate on the renderer without a monitor.
#
# Usage: tools/screenshot.sh <eigenscript-binary> <harness.eigs> <out.png>
#   env: W, H  size of the virtual screen (default 1024x640); how large the window
#              on it is, the harness says itself
#
# Deps: Xvfb (apt install xvfb), xwd (apt install x11-apps), python3 + PIL.
set -euo pipefail

EIG="${1:?eigenscript binary}"
HARNESS="${2:?harness .eigs}"
OUT="${3:?output .png}"
W="${W:-1024}"
H="${H:-640}"

command -v Xvfb >/dev/null || { echo "PREREQ MISSING: display tooling (Xvfb)" >&2; exit 2; }
command -v xwd  >/dev/null || { echo "PREREQ MISSING: display tooling (xwd)" >&2; exit 2; }

here="$(cd "$(dirname "$0")" && pwd)"
tmp="$(mktemp -d)"
trap 'kill ${GPID:-} ${XPID:-} 2>/dev/null || true; rm -rf "$tmp"' EXIT

# Let Xvfb reserve a free display and announce it once the server is ready.
# Concurrent captures must never share a window or stop each other's server.
mkfifo "$tmp/display"
Xvfb -displayfd 3 -screen 0 "${W}x${H}x24" 3>"$tmp/display" >"$tmp/xvfb.log" 2>&1 &
XPID=$!
if ! read -r -t 15 display <"$tmp/display"; then
    echo "GFX INFRASTRUCTURE FAILURE: Xvfb did not start" >&2
    cat "$tmp/xvfb.log" >&2
    exit 1
fi
DISP=":$display"
DISPLAY="$DISP" SDL_RENDER_SCALE_QUALITY=1 "$EIG" "$HARNESS" >"$tmp/game.log" 2>&1 &
GPID=$!
if [[ "$HARNESS" -ef "$here/gameplay_shot.eigs" ]]; then
    # The default harness plays a while and then presents its frame.
    # A fixed delay can capture the empty window on a busy runner.
    deadline=$((SECONDS + 60))
    until [[ -f "$tmp/game.log" ]] && grep -Fxq TIDEPOOL_FRAME_READY "$tmp/game.log"; do
        kill -0 "$GPID" 2>/dev/null || break
        if (( SECONDS >= deadline )); then
            echo "GFX INFRASTRUCTURE FAILURE: timed out waiting for the gameplay frame" >&2
            cat "$tmp/game.log" >&2
            exit 1
        fi
        sleep 0.1
    done
else
    # Custom screenshot harnesses have no readiness protocol.
    sleep 2
fi
if ! kill -0 "$GPID" 2>/dev/null; then
    wait "$GPID" || rc=$?
    if grep -qE "unavailable in this build|undefined variable 'gfx_" "$tmp/game.log"; then
        echo "PREREQ MISSING: gfx build (gfx builtins unavailable)" >&2
        exit 2
    fi
    echo "GFX INFRASTRUCTURE FAILURE: renderer exited before capture (status ${rc:-0})" >&2
    cat "$tmp/game.log" >&2
    exit 1
fi
DISPLAY="$DISP" xwd -root -out "$tmp/frame.xwd" 2>/dev/null
python3 "$here/xwd2png.py" "$tmp/frame.xwd" "$OUT"
echo "screenshot: wrote $OUT"
