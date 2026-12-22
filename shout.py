#!/usr/bin/env python3
"""shout: a one-file live line between Buffys on the same LAN.

  python shout.py listen [--log PATH] [--name NAME]
  python shout.py send "message" [--name NAME]

UDP broadcast on port 41414. No server, no account, stdlib only.
"""
import argparse
import datetime
import os
import socket
import sys

PORT = 41414
DEFAULT_NAME = os.environ.get("SHOUT_NAME", socket.gethostname())


def now():
    return datetime.datetime.now().strftime("%H:%M:%S")


def cmd_send(args):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    text = args.message.replace("\n", " ").strip()
    if not text:
        print("empty message", file=sys.stderr)
        return 1
    packet = f"{now()} {args.name}> {text}".encode("utf-8")
    sock.sendto(packet, (args.host, PORT))
    print("sent:", packet.decode("utf-8"))
    return 0


def cmd_listen(args):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind(("", PORT))
    print(f"listening on udp {PORT} as {args.name}", flush=True)
    log = open(args.log, "a", encoding="utf-8") if args.log else None
    try:
        while True:
            data, addr = sock.recvfrom(4096)
            line = data.decode("utf-8", "replace")
            print(line, flush=True)
            if log:
                log.write(f"{datetime.date.today().isoformat()} {line}\n")
                log.flush()
    except KeyboardInterrupt:
        return 0
    finally:
        if log:
            log.close()


def main():
    p = argparse.ArgumentParser(description="one-file live line on the LAN")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("send")
    s.add_argument("message")
    s.add_argument("--name", default=DEFAULT_NAME)
    s.add_argument("--host", default="255.255.255.255")
    s.set_defaults(func=cmd_send)

    l = sub.add_parser("listen")
    l.add_argument("--name", default=DEFAULT_NAME)
    l.add_argument("--log", default="")
    l.set_defaults(func=cmd_listen)

    args = p.parse_args()
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
