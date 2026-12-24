#!/usr/bin/env bash
# Parse-check every source with the runtime's linter, side by side. Errors
# fail; warnings are printed and do not; a linter that dies or says nothing has not
# looked, and that fails too. Without files it also asks whether a name has two
# meanings in one program, and whether every planted fault (make faults) still finds
# its text, or the list would go stale unseen.
#
#   tools/lint.sh EIGENSCRIPT [file...]
set -uo pipefail
cd "$(dirname "$0")/.."
[ $# -ge 1 ] || { echo "usage: tools/lint.sh EIGENSCRIPT [file...]" >&2; exit 2; }
EIG=$(readlink -f "$(command -v "$1")") || { echo "no EigenScript at $1" >&2; exit 2; }
shift
bad=0
if [ $# = 0 ]; then
    set -- ./*.eigs src/*.eigs tools/*.eigs
    said=$(EIGENSCRIPT=$EIG python3 tools/shared_names.py "$@") || { printf '  LINT FAIL\n%s\n' "$said"; bad=1; }
    if [ -e .git ]; then
        for f in tools/faults/*.py; do
            said=$(python3 tools/plant.py "$f" --lands) || { printf '  LINT FAIL %s\n%s\n' "$f" "$said"; bad=1; }
        done
    else
        echo "  not a git checkout: nobody asked whether the planted faults still land"
    fi
fi
export EIG
printf '%s\0' "$@" | xargs -0 -n 1 -P "$(nproc 2>/dev/null || echo 2)" bash -c '
    said=$("$EIG" --lint "$1" 2>&1)
    left=$?
    if [ $left -gt 1 ] || [ -z "$said" ]; then
        printf "  LINT FAIL %s: the linter left with %s and said: %s\n" "$1" "$left" "$said"
        exit 1
    fi
    if grep -qE "(^|: )error(\[|:)|^Error|[Pp]arse error" <<<"$said"; then
        printf "  LINT FAIL %s\n%s\n" "$1" "$(grep -E "error|Error" <<<"$said" | sed "s/^/       /")"
        exit 1
    fi
    grep -E "warning" <<<"$said" | sed "s/^/  /"
    exit 0' _
rc=$?
if [ $rc = 0 ] && [ $bad = 0 ]; then echo "lint clean: $# files"; else echo "lint FAILED"; exit 1; fi
