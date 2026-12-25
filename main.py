#!/usr/bin/env python3
"""One Line From Your Suitcase After the Trip — make.fun one-liner entry.

Workshop notes
--------------
Candidates considered:
  1. "You packed three weeks of clothes for a four-day trip, then sat on
     me in the airport like that was my fault."
     -> Specific and accusing, but the sitting gag leans slapstick and
        the grievance ends at the airport; nothing about coming home.
  2. "I survived baggage claim twice. The least you could do is open me
     before next month."
     -> Deadpan, but "survived baggage claim" could be said by any bag,
        and it only carries one grievance.
  3. "You stuffed a souvenir snow globe between my ribs and called it
     fragile; I called it Tuesday."
     -> Vivid, but the winking punchline breaks the tired voice.
  4. "Nine outfits for four days, dirty laundry for the flight home, and
     now a week by the door unopened. Happy vacation."
     -> Three suitcase-only grievances stacked in one tired breath:
        overpacking, hauling the laundry back, and being abandoned
        unopened by the door. The flat "Happy vacation." lands the
        accusation without a wink or stage direction. First run came in
        at 115 chars with room to spare, so the final version adds
        "your" to each grievance — the traveler should feel personally
        accused, not just described — and swaps the generic flight home
        for being dragged over two airport floors, a complaint only
        luggage can make. Four receipts, one flat sign-off.

Final pick: candidate 4. It sounds like a suitcase that has done the
maths, done the carrying, and is now doing the waiting.
"""

import os

LINE = (
    "Nine outfits for your four-day trip, dragged over two airport "
    "floors, home with your dirty laundry, unopened by the door all "
    "week. Happy vacation."
)

assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {path}")
    print(f"line ({len(LINE)} chars): {LINE}")


if __name__ == "__main__":
    main()
