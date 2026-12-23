#!/usr/bin/env python3
"""Beginner Santal-33-inspired perfume recipe: writes entry.txt (<=1000 chars)."""
import os

RECIPE = """Santal 33-style kitchen perfume, 100 g batch (~15% oils).
Need: 0.01 g scale, gloves, glass bottle, spray bottle.
Weigh: perfumer's alcohol 85 g; sandalwood oil 5 g; cedarwood oil 3 g; leather accord 2 g; orris (iris) butter 1.5 g; cypriol oil (dry papyrus feel) 1.5 g; ambroxan 1 g; cardamom oil 0.5 g; violet leaf absolute 0.5 g. Total: 100 g.
Method: 1) Stir ambroxan into alcohol until dissolved. 2) Add orris, sandalwood, cedar, cypriol, leather; swirl. 3) Add cardamom and violet last; cap, shake 1 minute. 4) Macerate 14 days in a cool dark cupboard, shaking daily in week one. 5) Cure 14 more days untouched; chill 2 hours, coffee-filter into spray bottle, label date/ingredients.
Safety: flammable; keep from flames, eyes, children. Patch-test a drop on inner elbow, wait 24 hours; stop if red/itchy. Respect supplier IFRA skin-safe limits; never on broken skin. Store upright away from heat and sunlight; use within 12 months."""


def main():
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
