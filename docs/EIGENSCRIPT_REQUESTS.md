# EigenScript requests from Tidepool

The first two things this game asked the language for, both granted, kept for
the reasoning. **What is open today is in [GAPS.md](../GAPS.md)**, each with its
upstream issue.

## 1. High-resolution monotonic timer builtin ✅ RESOLVED

**Resolved**: `monotonic_ns of null` ships in EigenScript, and everything here
that measures time uses it: `tools/cost.eigs` says what a tick and a frame cost.
The programs that shelled out to `date` are gone (#97).

**Want**: `monotonic_ns of null` → integer nanoseconds from a
monotonic source. Optionally `monotonic_ms`, `monotonic_us`.

**Why**: per-frame performance instrumentation needs sub-millisecond
precision. At 60fps a frame budget is 16.67 ms, and tick/render/idle
are each on the order of 1–5 ms.

**State then**: `timer_start` / `timer_elapsed` were documented as
second-granularity in the stdlib, which was coarser than a single
frame. The first benchmark here worked around it with:

```eigs
define now as:
    r is exec_capture of ["date", "+%s%N"]
    return num of (trim of r[1])
```

That shelled out to `/bin/date` and parsed its stdout once per
measurement. On a 2007 Pentium the fork+exec alone dominated the
thing being measured, so the benchmark reported noise.


**Implementation sketch**: `clock_gettime(CLOCK_MONOTONIC, ...)` on
Linux, `mach_absolute_time` on macOS, `QueryPerformanceCounter` on
Windows. Return i64 nanoseconds. No allocation per call.

## 2. Stdlib module resolution for external projects ✅ RESOLVED

**Resolved**: `load_file` now also resolves exe-dir-relative and system paths —
it tries `<exe_dir>/../<path>`, `<exe_dir>/../lib/eigenscript/<path>`, and
`~/.local/lib/eigenscript/<path>`, so a script run from any directory finds the
stdlib alongside the binary (shipped from the "possible fixes" below).

**Want**: `load_file of "lib/test.eigs"` (or `import test`) should find
EigenScript's stdlib modules regardless of the caller's working directory.

**Why**: the tests of Tidepool used the bare `assert` builtin instead of
`lib/test.eigs` because the load path only searched relative to the script
file and CWD — neither of which is the EigenScript install directory when
running a game.

**State then**: `load_file` resolution order was:
1. Relative to CWD
2. Relative to the script file's directory
3. Relative to the script file's parent directory

None of these found `~/EigenScript/lib/` when running `~/Tidepool/test.eigs`.

**Impact**: any project outside the EigenScript tree couldn't use the stdlib
test framework, format utilities, or any library module without copying
files or symlinking.

**Possible fixes**:
- `EIGENSCRIPT_LIB` env var pointing to the stdlib directory
- Bake the install prefix into the binary at compile time
- `import` searches a known system path (e.g. `~/.local/lib/eigenscript/`)
- Ship stdlib modules alongside the binary on `make install`
