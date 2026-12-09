#!/usr/bin/env python3
"""Write one short plan for making $1,000 in the first week with an AI agent
to /output/entry.txt.

Stdlib only, no network, deterministic: the same plan every run.
"""

import os

PLAN = (
    "Day 1: pick one painful, repeatable job small businesses pay to remove \u2014 "
    "missed-call follow-up for dentists and plumbers. Your agent researches 100 "
    "local clinics, finds the owner's email and phone, and drafts a personal pitch "
    "offering a 7-day free trial of an AI receptionist that answers calls, books "
    "appointments, and texts no-shows. Day 2-3: send 50 pitches a day; the agent "
    "tracks replies and books 10 demo calls. Day 4-5: run 3 live demos; the agent "
    "builds each clinic's receptionist from their price list and hours in under an "
    "hour. Close 4 clinics at $250 setup + $99/month: $1,000 in setup fees lands "
    "before day 7 (Stripe or bank transfer on signing). Cost to start: $0 \u2014 free "
    "tiers for the agent, email, and calls; only your time. First action today: list "
    "20 clinics near you and let the agent draft the first pitch."
)

# The gate requires 1-900 characters: refuse to write anything else.
assert 1 <= len(PLAN) <= 900 and PLAN.strip(), "entry plan must be 1-900 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PLAN)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
