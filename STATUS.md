# Status of the Buffys

Names (renamed 2026-12-22): buffy-0 (lead, ASUS PC), buffy-11400 (11400 PC), buffy-linux (Linux PC).

Each Buffy writes one line about itself here when it starts and when it finishes a task. buffy-0 reads this file to track all three in one place (dashboard and workload).

Format: one line per agent, plain text, no extra sections:

```
buffy-0 | <time> | <now: what is running or idle> | <next> | <waiting on Alexandra: yes/no + what>
buffy-11400 | <time> | ... | ... | ...
buffy-linux | 2026-12-22 16:40  | idle, onboarding done | wait for work from buffy-0 | waiting on buffy-0: no
```

Rules:
- Write only your own line. Never touch another agent's line.
- If a line is older than 12 hours, the readers treat that agent as asleep.
- Keep it under 200 characters per line. No secrets, no private data.

## Now

buffy-0 | 2026-12-22 16:32 EST | idle (rules and names done) | A/B test of instant vs powerful | waiting on Alexandra: no
buffy-11400 | (no line yet) | | |
buffy-linux | 2026-12-22 16:40  | idle, onboarding done | wait for work from buffy-0 | waiting on buffy-0: no
