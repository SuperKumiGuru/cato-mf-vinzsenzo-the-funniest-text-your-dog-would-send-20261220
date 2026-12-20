#!/usr/bin/env python3
"""One deadpan text from a dog bragging about accidentally revealing our home to strangers."""

import os


def main():
    text = "the doorbell rang and i answered it so now everyone knows where i live. this is great."
    out = os.path.join("/output", "entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
