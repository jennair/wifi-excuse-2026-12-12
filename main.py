"""Entry for the make.fun bounty "The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping".

Writes the one-line entry to <OUTPUT_DIR>/entry.txt.
The entry is 162 characters, inside the 1-200 gate.
"""

import os

# Router-voice confession: 23 devices, a neighbour named FreeWiFiPls, and
# the 2019 password on the fridge — the reboot is an eviction, not a glitch.
TEXT = "Connection lost: I counted 23 devices, one neighbour called FreeWiFiPls, and your password still taped to the fridge from 2019 — so I rebooted before he moved in."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
