# SPDX-License-Identifier: MIT
"""Cold email formula any sales team can send.

Writes one reusable, copy-paste-ready cold email formula (five subject
variants, personalized opener, one CTA, Day-3 follow-up) to /output/entry.txt.
Fill the bracketed placeholders and send; it works for any product.
"""
import os

ENTRY = """SUBJECT (pick one):
1. [Company] + [pain in 3 words]?
2. Saw [trigger] at [Company]
3. [Outcome] for [team], without [pain]
4. [FirstName], idea for [goal]
5. Quick fix for [pain]?

Hi [FirstName],

Saw [trigger: launch/hire/post] at [Company] — that usually makes [pain] harder before it gets easier.
(No trigger? Swap in: Most [team] leaders tell us [pain] eats [hours/cost] a week — true at [Company]?)

We help [peer type] [measurable outcome] by [mechanism in 5 words], without [usual friction]. [Peer] got [result] in [timeframe].

Worth a look? Reply "send" and I'll share a 2-minute breakdown for [Company] — no call needed. Not a priority? Say so and I'll close the loop.

[Name]
[Role], [YourCompany]

P.S. Happy to send the [peer] numbers first if that's easier.

FOLLOW-UP (Day 3, same thread):
[FirstName] — one thing I left out: [insight/resource tied to pain]. Want it sent over, or should I check back next quarter?
[Name]
"""


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
