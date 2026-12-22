## What does this PR do?

<!-- Brief description of the change -->

## Checklist

- [ ] `make lint` is clean and `make test` passes locally
- [ ] Added/updated a test for any change to the rules (`test_rules.eigs`), and saw it fail without the change
- [ ] Followed the design priority order (AI > physics > gameplay > graphics) and the `game_tick` performance rules in [CLAUDE.md](../CLAUDE.md)
- [ ] A changelog entry in `changes/` (if a player or a developer would notice)
- [ ] For a change of the rules: ran `eval_policy.eigs`, and bred the mind again if it no longer passes
