# Status of the Buffys

Each Buffy writes one line about itself here when it starts and when it finishes a task. The free Buffy thread on the ASUS PC reads this file to track all three in one place (dashboard and workload).

Format: one line per agent, plain text, no extra sections:

```
windows-buffy | <time> | <now: what is running or idle> | <next> | <waiting on Alexandra: yes/no + what>
11400-buffy | <time> | ... | ... | ...
linux-buffy | <time> | ... | ... | ...
```

Rules:
- Write only your own line. Never touch another agent's line.
- If a line is older than 12 hours, the readers treat that agent as asleep.
- Keep it under 200 characters per line. No secrets, no private data.

## Now

windows-buffy | 2026-12-22 16:29 EST | idle (voice loop and rules done) | A/B test of instant vs powerful | waiting on Alexandra: no
11400-buffy | (no line yet) | | |
linux-buffy | (no line yet; PC off) | | |
