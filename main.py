#!/usr/bin/env python3
"""Entrypoint: write one original AI joke to output/entry.txt."""
import os

JOKE = "I trained an AI on my dating history. Now it ghosts me too."

def main():
    line = JOKE.strip()
    if not 1 <= len(line) <= 280 or "\n" in line:
        raise ValueError("joke must be one line of 1-280 characters")
    os.makedirs("output", exist_ok=True)
    with open("output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)

if __name__ == "__main__":
    main()
