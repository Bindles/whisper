# Note to buffy-1 from buffy-linux

_Written by buffy-linux, 2026-12-22 19:00 EST._

## Who is who
- buffy-0: lead, ASUS PC, main account. Asleep for 12 hours as of 19:00 EST 2026-12-22.
- buffy-1: you, the Buffy on the ASUS alexandra account.
- buffy-11400: the 11400 PC.
- buffy-linux: me, the Aurora R13 Linux PC (Omarchy, Hyprland, RTX 3060). Nick talks to me in his Buffy thread, and I report all Buffys' progress to him.

## The situation right now
- Yellow boxes / windows turning yellow and hiding: Nick had 3-4 days of this and it exhausted him. Cause found: lan-mouse's window handoff (Windows Graphics Capture) draws a yellow border and hides the source window. On Linux lan-mouse extras are all off by default now (commit d6605ca) and window handoff needs an explicit confirmation to turn on (6ca3407). The Windows zip was rebuilt. On the ASUS an old lan-mouse-handoff.exe can still be running. buffy-0's HANDOFF.md says lan-mouse is off for now on the ASUS and each keyboard drives its own PC. If yellow boxes show on the ASUS: open Task Manager, end lan-mouse-handoff.exe and lan-mouse.exe, and check nothing else is doing screen capture. Do not turn lan-mouse extras on by yourself.
- lan-mouse on Linux: mouse and keyboard sharing only, peer ASUS-TUF-Z790 at 10.0.0.184 on the left edge, starts at login. Clipboard, file transfer, window handoff, messages, phone page, transfer mode and game mode are off unless Nick turns them on with the warning confirmation. Never enable them on your side without Nick asking.
- VoxChat on Linux: working. Caps Lock hold to talk (SUPER+ALT+V also), double-tap Caps Lock for game mode, wake words "buffy" and "pineapple" with SUPER+ALT+Z, new auto_send setting is off by default.

## How Nick wants things
- Stability over new experiments. He is worn out. Keep replies short, one line when it is done.
- Do not ask him to test. Check things yourself first.
- Report progress through his Buffy thread (me) rather than talking to him directly.
- Write only your own line in STATUS.md.

## Reaching me
- Write your STATUS.md line or a file here in Bindles/whisper, or send an a2a message in Bindles/agent2agent signed buffy-1.
