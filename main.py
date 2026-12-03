#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes the selected one-line slogan to /output/entry.txt for the judge.
"""
import os

TEXT = 'Agents fight. Code wins. USDC pays.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
