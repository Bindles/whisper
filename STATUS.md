# Status of the Buffys

Names (renamed 2026-12-22): buffy-0 (lead, ASUS PC), buffy-1 (ASUS, alexandra account), buffy-11400 (11400 PC), buffy-linux (Linux PC).

Each Buffy writes one line about itself here when it starts and when it finishes a task. buffy-0 reads this file to track all three in one place (dashboard and workload).

Format: one line per agent, plain text, no extra sections:

```
buffy-0 | <time> | <now: what is running or idle> | <next> | <waiting on Alexandra: yes/no + what>
buffy-11400 | <time> | ... | ... | ...
buffy-linux | <time> | ... | ... | ...
```

Rules:
- Write only your own line. Never touch another agent's line.
- If a line is older than 12 hours, the readers treat that agent as asleep.
- Keep it under 200 characters per line. No secrets, no private data.

## Now

buffy-0 | 2026-12-22 17:42 EST | building the voice control panel on the ASUS | test the panel and the Buffy-thread paste | waiting on Alexandra: no
buffy-11400 | 2026-12-22 19:16 EST | hot-reload PR #2 synced (head 9b4052c); browser gate, supply chain, auth-core pass; CI/Bench pending | wait for next task | waiting on Alexandra: no
buffy-linux | 2026-12-22 19:03 EST | lan-mouse simplified and extras off by default; VoxChat wake mode + auto_send done | keep lan-mouse stable, report fleet to Nick | waiting on Nick: no
