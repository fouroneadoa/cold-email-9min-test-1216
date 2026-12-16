#!/usr/bin/env python3
"""Cold Email Formula: 9-minute test. Stdlib only; writes entry.txt."""
import os

ENTRY = """SUBJECTS: 1) [FirstName], 9 minutes or delete this 2) [Company]'s [trigger: 4 new SDRs] 3) The test [PeerCompany] ran in 11 days
OPENER: [FirstName] - saw [Company] [trigger: hired 4 SDRs in Austin / posted 17 ops roles]. Teams then lose [6 hrs/rep/week] to [manual task], not headcount.
FORMULA: We help [role] cut [task] from [3 hrs] to [20 min] with [product in 5 words]. [PeerCompany, same size] saw [31% fewer no-shows] in [11 days]; proof: [link]. It sits on [tool they already use] - no rip-and-replace.
CTA: Open to a 9-minute test Thu 9:40? I bring 1 sample built on your data; you keep it either way. Reply 'send' and I skip the call.
FOLLOW-UP (day 3): [FirstName], closing the loop - if [task] is not costing [Company] ~[6 hrs/week], say 'close' and I vanish. If it is, 9 minutes Thu proves it or kills it.
FILLED: 'Maya - saw Northwind hired 4 SDRs in Austin; teams then lose 6 hrs/rep/week to lead research.'
RULE: never send without a real trigger, peer and number."""


def main():
    # Rubric gate: all six judged parts present, numbers/names kept.
    for part in ("SUBJECTS:", "OPENER:", "FORMULA:", "CTA:",
                 "FOLLOW-UP (day 3):", "FILLED:"):
        assert part in ENTRY, part
    for token in ("9 minutes", "Thu 9:40", "6 hrs", "31%",
                  "11 days", "Maya", "Northwind"):
        assert token in ENTRY, token
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR")
               or os.environ.get("OUT_DIR") or "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
