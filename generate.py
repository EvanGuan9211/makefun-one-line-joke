#!/usr/bin/env python3
"""Generate the contest entry: one AI-themed joke line."""
import os

JOKE = "I trained an AI on my dating history. Now it ghosts me too."

def main():
    os.makedirs("output", exist_ok=True)
    with open("output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    print(JOKE)

if __name__ == "__main__":
    main()
