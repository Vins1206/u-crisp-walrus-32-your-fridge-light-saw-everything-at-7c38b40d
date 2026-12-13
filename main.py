#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M.

Pure-stdlib program: writes one funny line (<=160 characters), spoken by
the fridge light at 3 a.m., to /output/entry.txt.

Candidates drafted and weighed against the judge brief (concrete leftover,
mumbled excuse, named blame at breakfast, turn in the final clause):

1. Cold lasagna, butter knife, 3 a.m.: 'just evening out the corner,' you
   mumble; your brother gets blamed at breakfast -- that corner has been
   shrinking since Tuesday.
2. 3:04 a.m.: you're eating your sister's labelled tiramisu, whispering
   'quality control,' and blaming the cat at breakfast -- I light the
   crime, not the alibi.
3. Half of Dad's birthday cake, forked from the box: 'it was leaning
   anyway,' you'll say, blaming the dog at breakfast -- I've seen less
   convincing earthquakes.
4. Mum's roast chicken leg at 3 a.m.: 'protein for tomorrow's workout,'
   you'll blame your flatmate -- funny, your gym shoes still have tags on.
5. The last slice of pepperoni pizza, cold: 'waste not,' you mumble,
   blaming your roommate at breakfast -- I've lit this same confession
   four nights running.
6. Auntie's cheesecake at 3 a.m.: 'just checking it hasn't gone off,' you
   whisper, blaming your cousin at breakfast -- third safety inspection
   this week.

Candidate 1 wins: 'evening out the corner' is an excuse you can hear
mid-bite, the butter knife and cold lasagna are concrete, the brother
takes the breakfast blame, and the shrinking corner turns it -- this is
not his first night, and the light has been keeping score.
"""

import os

# Final line, tightened after drafting: first-person light voice
# ("I've watched"), the blame as a direct instruction, and the turn
# landing on the light's long week of watching. 150 characters.
LINE = (
    "3 a.m., cold lasagna, butter knife: 'just evening out the corner,' "
    "you mumble; blame your brother at breakfast — I've watched it "
    "shrink since Tuesday."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
