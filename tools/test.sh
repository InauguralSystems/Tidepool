#!/usr/bin/env bash
# Run every headless check side by side, one process each.
#
#   tools/test.sh EIGENSCRIPT [name...]     all checks, or only the named ones
#
# A test file enrols itself with a line near its top:
#
#   # test: All pacing tests passed     run it; it must exit 0 and print this
#   # test-writes: All saves passed     the same, in a private copy, because
#                                       the program writes files
#   # manual: opens a window            never run here, and why
#
# A test_*.eigs with none of these fails the run, so a new test cannot be
# left out by accident. As many checks run at once as there are processors.
set -uo pipefail
cd "$(dirname "$0")/.."
[ $# -ge 1 ] || { echo "usage: tools/test.sh EIGENSCRIPT [name...]" >&2; exit 2; }
EIG=$(readlink -f "$(command -v "$1")") || { echo "no EigenScript at $1" >&2; exit 2; }
shift
LOGS=$(mktemp -d)
trap 'rm -rf "$LOGS"' EXIT

names=() marks=() modes=() cmds=() manual=0 bad=0
add() { names+=("$1"); modes+=("$2"); marks+=("$3"); cmds+=("$4"); }
for f in test_*.eigs; do
    line=$(grep -m1 -E '^# (test|test-writes|manual): .' "$f" || true)
    case $line in
        '# test: '*) add "${f%.eigs}" here "${line#\# test: }" "$f" ;;
        '# test-writes: '*) add "${f%.eigs}" copy "${line#\# test-writes: }" "$f" ;;
        '# manual: '*) manual=$((manual + 1)) ;;
        *) echo "  FAIL ${f%.eigs}: no '# test:', '# test-writes:' or '# manual:' line"; bad=1 ;;
    esac
done
# The trainer checks itself: a few real updates must bring its loss down.
add training_smoke copy "Training smoke passed" \
    "train.eigs --training-check --episodes 1 --seed 80 --ticks 31 --batch 8 --buffer 128"

if [ $# -gt 0 ]; then
    for want in "$@"; do
        printf '%s\n' "${names[@]}" | grep -qx "${want%.eigs}" || { echo "no check named $want" >&2; exit 2; }
    done
fi

one() { # index
    local dir=. t0=$EPOCHREALTIME rc=0 copy=
    if [ "${modes[$1]}" = copy ]; then
        copy=$(mktemp -d)
        cp -r ./*.eigs src eigs.json "$copy"/
        [ ! -d models ] || cp -r models "$copy"/
        mkdir -p "$copy/models"
        dir=$copy
    fi
    # shellcheck disable=SC2086 -- a command and its arguments, on purpose
    (cd "$dir" && "$EIG" ${cmds[$1]} </dev/null) >"$LOGS/$1" 2>&1 || rc=$?
    [ -z "$copy" ] || rm -rf "$copy"
    local t1=$EPOCHREALTIME
    local ms=$(((${t1/./} - ${t0/./}) / 1000))
    if [ $rc = 0 ] && grep -qF "${marks[$1]}" "$LOGS/$1"; then
        printf '  ok   %5d ms  %s\n' "$ms" "${names[$1]}"
        return 0
    fi
    printf '  FAIL %5d ms  %s (exit %d, wanted "%s")\n%s\n' "$ms" "${names[$1]}" "$rc" "${marks[$1]}" \
        "$(tail -8 "$LOGS/$1" | sed 's/^/       /')"
    return 1
}

slots=$(nproc 2>/dev/null || echo 2)
running=0 ran=0
for i in "${!names[@]}"; do
    if [ $# -gt 0 ] && ! printf '%s\n' "${@%.eigs}" | grep -qx "${names[$i]}"; then continue; fi
    if [ "$running" -ge "$slots" ]; then wait -n || bad=1; running=$((running - 1)); fi
    one "$i" &
    running=$((running + 1)) ran=$((ran + 1))
done
while [ "$running" -gt 0 ]; do wait -n || bad=1; running=$((running - 1)); done

if [ $bad = 0 ]; then echo "all $ran headless checks passed ($manual more run by hand)"; else echo "headless checks FAILED"; fi
exit $bad
