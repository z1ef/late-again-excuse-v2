#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off (make.fun).

Writes one excuse for arriving late to /output/entry.txt: a single
sentence under 140 characters. The laugh comes first, believability
second. Two beats: the elevator stopping on every floor (a delay
everyone has suffered, and the actual reason for being late), then
one exact, unexpected detail -- a man getting in with a tuba -- as
the escalation. The line stays sayable out loud: nothing in it could
not happen on a real morning.
"""
import os

EXCUSE = "The elevator stopped on every floor, and on the third a man got in with a tuba."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")

if __name__ == "__main__":
    main()
