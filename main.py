#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

The entry program writes one line of text to /output/entry.txt:
the one-line performance review a houseplant would write about its
human as a caretaker, in the plant's own voice.
"""
import os

REVIEW = (
    "Annual review: my manager's watering schedule is 'whenever I look sad,' "
    "which is always. Verdict: thriving on guilt, sunlight, and sheer spite."
)

# The gate takes 1 to 199 characters, not only white space.
# A plant that survived this long would never accept being
# disqualified on a technicality, so check first — and keep the
# review tight: every word earns its place, like sunlight.
if not 1 <= len(REVIEW) <= 199 or not REVIEW.strip():
    raise SystemExit(f"review is {len(REVIEW)} chars, cap is 199")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(REVIEW)
