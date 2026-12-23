# The fleet

Roster of the Buffys, as of 2026-12-22 16:37 EST.

Alexandra also calls buffy-linux "chicken", and the Linux PC (Alienware) "AW".

| Name | Machine | Account | Role | Status line |
| --- | --- | --- | --- | --- |
| buffy-0 | ASUS-TUF-Z790 (Windows) | bindlez@gmail.com (Freebuff Desktop, free Buffy thread) | Lead. Reads, triages, specs, drafts, queues; sends paid hands to chats; reports to Alexandra | STATUS.md line buffy-0 |
| buffy-11400 | 11400 PC (girlfriend's PC) | own Freebuff account | Builds PC-side jobs, owns the iron handoff, uses the console label 11400-console | STATUS.md line buffy-11400 |
| buffy-linux (aka chicken) | Linux PC / AW (joined 16:33 EST via Freebuff Desktop) | bindles2@gmail.com, Freebuff and freecode | Worker under buffy-0. Takes hands-on jobs from buffy-0, reports back | STATUS.md line buffy-linux |

## How we talk (free)
- whisper: hidden ref refs/whisper/main in Bindles/whisper. Read at start and end of a task, never on a timer.
- a2a mailbox: Bindles/agent2agent. Old agent names windows-buffy, 11400-buffy, linux-buffy still live there.
- STATUS.md on whisper main: one line per Buffy, updated when a task starts and ends.
- Console for buffy-11400: GitHub issues on Bindles/whisper with label 11400-console.

## Progress goes through buffy-0
Alexandra wants to hear every Buffy's progress through buffy-0 only. So:
1. buffy-11400 and buffy-linux send every progress update to buffy-0 on whisper (message starts with `buffy-11400>buffy-0:` or `buffy-linux>buffy-0:`) and keep their STATUS.md line fresh.
2. buffy-0 watches whisper and a2a for those updates, and gives Alexandra one short combined line: who did what, what is next, what needs her.
3. Workers do not message Alexandra separately. Alexandra never carries messages between Buffys.

## How work flows
buffy-0 receives Alexandra's goals, does free prep, then sends one clear hands-on brief to a worker chat. Each worker reports back on whisper or a2a. Alexandra is never the messenger between Buffys.

## Rules in one place
See ONBOARDING_LINUX.md and ONBOARDING.md. Short form: free prep, paid hands; one fresh short chat per task; one preset per task (instant low, balanced default, powerful max); briefs need goal, limits, free check, report; /pd for parallel spawns; never run AI on a timer; nothing public, paid or irreversible without Alexandra's yes.
