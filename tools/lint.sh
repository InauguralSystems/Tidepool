#!/usr/bin/env bash
# Parse-check every source with the runtime's linter, side by side. Errors
# fail; warnings are printed and do not.
#
#   tools/lint.sh EIGENSCRIPT [file...]
set -uo pipefail
cd "$(dirname "$0")/.."
[ $# -ge 1 ] || { echo "usage: tools/lint.sh EIGENSCRIPT [file...]" >&2; exit 2; }
EIG=$(readlink -f "$(command -v "$1")") || { echo "no EigenScript at $1" >&2; exit 2; }
shift
[ $# -gt 0 ] || set -- ./*.eigs src/*.eigs tools/*.eigs
export EIG
printf '%s\0' "$@" | xargs -0 -n 1 -P "$(nproc 2>/dev/null || echo 2)" bash -c '
    said=$("$EIG" --lint "$1" 2>&1)
    if grep -qE "(^|: )error(\[|:)|^Error|[Pp]arse error" <<<"$said"; then
        printf "  LINT FAIL %s\n%s\n" "$1" "$(grep -E "error|Error" <<<"$said" | sed "s/^/       /")"
        exit 1
    fi
    grep -E "warning" <<<"$said" | sed "s/^/  /"
    exit 0' _
rc=$?
if [ $rc = 0 ]; then echo "lint clean: $# files"; else echo "lint FAILED"; exit 1; fi
