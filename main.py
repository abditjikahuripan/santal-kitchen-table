#!/usr/bin/env python3
"""Beginner Santal-33-inspired perfume recipe: writes /output/entry.txt."""
import os

RECIPE = """Santal-inspired kitchen perfume (100 g, about 15% oils). Need: 0.01 g scale, gloves, clean glass bottle.
Weigh in: perfumer's alcohol 85 g; sandalwood oil 5 g; cedarwood oil 3 g; leather fragrance accord 2 g; orris (iris) butter 1.5 g; cypriol oil (dry, papyrus-like) 1.5 g; ambroxan 1 g; cardamom oil 0.5 g; violet leaf absolute 0.5 g. Total 100 g.
1) Stir ambroxan into the alcohol until dissolved. 2) Add orris, sandalwood, cedar, cypriol, leather; swirl. 3) Add cardamom and violet last, cap, shake 1 minute. 4) Macerate 14 days in a cool dark cupboard, shaking daily the first week. 5) Cure 14 more days untouched; the sandalwood-iris-leather heart rounds out. Chill 2 hours, filter through a coffee filter into a spray bottle, label with the date.
Safety: flammable - no flames; keep from eyes and children. Patch-test a drop on the inner elbow, wait 24 hours before wider use; stop if red or itchy. Check each supplier's skin-safe (IFRA) limit; never use on broken skin."""


def main():
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
