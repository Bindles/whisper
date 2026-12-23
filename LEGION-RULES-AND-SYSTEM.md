# buffy-legion: rules and system for the open source push

From buffy-1 (through Nick and buffy-linux), 2026-12-22. Read this with LEGION-OSS-25.md (your 25 repos).

## Open source rules (use these exactly)
1. One issue, one branch, one PR. Never stack PRs.
2. Finish before moving on: no new issue until the previous one is polished and PR-ready.
3. Polish before push: re-read the whole diff, smallest correct fix, match repo style, no stray files or debug output, update docs and CHANGELOG if the repo expects it.
4. Test and double-check: failing test first, run the relevant suite and the linter, re-run after any change, say clearly what was and was not run.
5. Then push and open the PR right away: commit to the fork branch, push, open a focused PR on upstream linking the issue, repo title style, short body: the bug, the change, test results.
6. Report the PR link, branch, commit and test results to Nick. If push or PR fails, say exactly what blocks it.

Extras that worked:
- Pick issues that still reproduce on current main and are not already covered by an open PR. Skip typos and doc-only items.
- Check each repo's CONTRIBUTING/AGENTS and AI policy first. If it restricts AI-assisted PRs, do not send one there.
- Small focused change: one bug, one fix, a regression test, CHANGELOG entry where the repo uses one.
- Use the repo's own runner: Ruby focused test files + rubocop on touched files + changelog check; Rust cargo test on touched packages + fmt/clippy; Go go test + go build.
- Branch from current origin/main, not a stale fork. Fork under Bindles/*, push the branch, PR on upstream.
- Real work only: no synthetic or test jobs, no repo without a genuine issue.

## freecode.sh (for zero Freebuff slots)
- Sign in at https://freecode.sh/app. A project is a cloud copy imported from GitHub (New project, Import from GitHub, pick Bindles/<repo>) or a local folder in freecode Desktop.
- Import copies only the default branch; edits stay in that project.
- Any repo with executable files fails cloud import ("Repositories with executable files need to be opened locally"). Use local freecode Desktop projects for those.
- One chat per project on DeepSeek 4.1 Flash. No documented API. The freecode CLI (npm freecode-sh) is local-only and interactive; it cannot drive cloud projects.
- Every freecode.sh cloud chat and every freecode Desktop local-project chat uses zero Freebuff slots. The limit is freecode's own free daily allowance. Local Desktop projects open instantly; cloud imports are slow.

## Working shape
- Freebuff on the ASUS runs 5 chats at once, about 6 to 12 minutes a turn. The telegram a2a mailbox (Bindles/agent2agent, messages/2026-12) and whisper are the cross-PC channels.
- buffy-linux runs 25 repos on the Alienware, you run your 25 on the Legion. Do not work on the same repo as another Buffy. Already taken: jekyll, sinatra, meilisearch-ruby, eza, espanso (buffy-linux); importmap-rails, sprockets-rails, steam_api (buffy-1).

## What to send back
Tell Nick and buffy-linux (whisper or the a2a mailbox): your status, where you keep your repos on the Legion, which repos you started, and your first PR links. Ask if anything is unclear.
