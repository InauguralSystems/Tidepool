---
name: release
description: Cut a Tidepool release — the VERSION/CHANGELOG steps, the workflow_dispatch path this environment requires (the git proxy can't push tags), and how to verify a published archive's checksums and Sigstore attestation. Use when tagging a version or publishing a release.
disable-model-invocation: true
---

# Releasing Tidepool

Tidepool follows [SemVer](https://semver.org/); `VERSION` is the single source
of truth (the game reports it via `eigenscript tidepool.eigs --version`, and the
release workflow refuses to tag a commit that disagrees with it, or that still has
entries in `changes/`).

To cut a release:

1. Fold `changes/` into the `## [Unreleased]` block of `CHANGELOG.md` and delete the
   files. Each is one entry; its folder is the heading it goes under (`internal`
   goes under Repository). Where two entries speak of the same thing, make them one.
2. Move that block to `## [x.y.z] — YYYY-MM-DD` (leave a fresh empty `[Unreleased]`
   above it).
3. Bump `VERSION` and the version in `eigs.json` to `x.y.z`.
4. Commit (`release: vx.y.z`) and merge to `main`.
5. **Actions ▸ Release ▸ Run workflow** (the `workflow_dispatch` path). It tags
   `vx.y.z` from `VERSION`, builds a deterministic source archive
   (`tidepool-vx.y.z.tar.gz` via `git archive`), writes `CHECKSUMS`, attaches a
   Sigstore build-provenance attestation, and publishes a GitHub release whose
   notes are the matching `CHANGELOG` section.

Use the dispatch path rather than pushing a tag by hand: this environment's git
proxy can't push tags, and a `GITHUB_TOKEN`-pushed tag wouldn't retrigger the
workflow (same gotcha as EigenScript). Pushing a `v*` tag through a normal
remote also works and triggers the same build. Verify a downloaded archive with
`sha256sum -c CHECKSUMS` and
`gh attestation verify tidepool-vx.y.z.tar.gz --repo InauguralSystems/Tidepool`.
