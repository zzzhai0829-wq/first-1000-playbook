#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes one short plan (at most 900 characters) for making $1,000 in the
first week with an AI agent, to /output/entry.txt.

The plan is a fixed, deterministic text: every run writes byte-identical
output. No network, no randomness, no arguments.
"""

import os
import sys

PLAN = (
    "Day 1: pick one offer \u2014 a $250 one-page website with online booking for local service "
    "businesses (salons, dentists, plumbers). Your agent finds 150 businesses in your city with no website "
    "or no booking button, from Google Maps and Facebook, and writes each owner a short email naming one "
    "thing their page is missing. Start-up cost: $0 \u2014 free-tier agent, free hosting, payment by Stripe "
    "payment link. Days 2\u20134: send 50 emails a day; expect about 12 replies and 5 buyers. The agent builds "
    "each site from the business's own photos and words in under an hour; you check it before it goes live. "
    "Days 5\u20137: deliver, take $250 per site by card link, fix anything the same day. Math: 5 \u00d7 $250 = "
    "$1,250, minus ~$36 Stripe fees (2.9%) = $1,214 in your account \u2014 one no-show still leaves you over "
    "$1,000. First action today: list 20 salons near you with no booking button."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".write-test")
        with open(probe, "wb") as f:
            f.write(b"")
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = PLAN.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    # Self-check: read the entry back and confirm it is the plan we meant
    # to write, within the 900-character limit; fail loudly otherwise.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != PLAN or not 1 <= len(written) <= 900:
        print("error: entry failed self-check", file=sys.stderr)
        return 1
    print("wrote %d bytes, %d characters to %s" % (len(data), len(PLAN), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
