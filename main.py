#!/usr/bin/env python3
"""A pillow defends itself in court for making its owner late."""

import os


def main():
    # The pillow pleads its case: soft, sincere, and suspiciously specific.
    line = (
        "Objection, Your Honor: I never trapped his head — I just held it "
        "hostage until his dreams filed a complaint about the 9 a.m. meeting."
    )
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
