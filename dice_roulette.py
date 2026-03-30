#!/usr/bin/env python3
"""Dice Roulette - Roll a 6 and a random desktop file gets deleted."""

import os
import random
import sys
import shutil

DESKTOP = os.path.expanduser("~/Desktop")
SELF = os.path.abspath(__file__)


def get_desktop_files():
    """List files/folders on the desktop, excluding this script."""
    entries = []
    for name in os.listdir(DESKTOP):
        full = os.path.join(DESKTOP, name)
        if os.path.abspath(full) != SELF:
            entries.append(full)
    return entries


def wipe(path):
    """Delete a file or directory."""
    if os.path.isdir(path):
        shutil.rmtree(path)
    else:
        os.remove(path)
    print(f"  WIPED: {os.path.basename(path)}")


def self_destruct():
    """Delete this script."""
    os.remove(SELF)
    print("Game deleted. Goodbye.")


def main():
    print("=" * 50)
    print("         DICE ROULETTE")
    print("=" * 50)
    print()
    print("RULES:")
    print("  - A dice is rolled (1-6).")
    print("  - If you roll a 6, a RANDOM file or folder")
    print("    on your Desktop gets PERMANENTLY DELETED.")
    print()
    print("THIS IS NOT A JOKE. FILES WILL BE DESTROYED.")
    print()

    answer = input("Do you accept the risk? (yes/no): ").strip().lower()

    if answer != "yes":
        print()
        print("Smart choice. Removing the game...")
        self_destruct()
        sys.exit(0)

    print()
    roll = random.randint(1, 6)
    print(f"  You rolled a... {roll}!")
    print()

    if roll == 6:
        targets = get_desktop_files()
        if not targets:
            print("  No files to wipe. You got lucky.")
        else:
            victim = random.choice(targets)
            name = os.path.basename(victim)
            if os.path.isdir(victim):
                count = sum(len(f) for _, _, f in os.walk(victim))
                size = sum(
                    os.path.getsize(os.path.join(d, f))
                    for d, _, files in os.walk(victim)
                    for f in files
                )
                print(f"  Oh no...")
                print(f"  '{name}/' - {count} files, {size / 1024:.1f} KB")
                print(f"  Gone. All of it.")
            else:
                size = os.path.getsize(victim)
                print(f"  Oh no...")
                print(f"  '{name}' - {size / 1024:.1f} KB")
                print(f"  Gone forever.")
            wipe(victim)
            print()
            print("  Hope that wasn't important.")
    else:
        print("  You're safe... this time.")

    print()


if __name__ == "__main__":
    main()
