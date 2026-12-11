# Strategy

## Chosen line

> I typed 'goodbye, love you' at 1% to Mom, though really I meant the charger I still hadn't plugged in.

The line is 102 characters, within the 1–140 character gate, and is written as a single UTF-8 line.

## Why it fits the judging criteria

The judge brief in RULES.txt weighs the lines in this order:

1. **It is a joke on one line about a phone dying at 1% battery.** The line is set explicitly at 1%, and the hurried "goodbye" text plus the unplugged charger make the phone's death at 1% the situation being joked about.
2. **The moment is instantly recognisable.** It combines two details named in the brief: the hurried goodbye text sent in a panic at the last percent, and pleading attention to the charger — here, the charger that was never actually plugged in.
3. **The turn or reveal is unexpected.** The line opens as if it were a sincere farewell to Mom, then redirects the affection: the "love you" was really meant for the charger. That redirect arrives in the final clause, so the laugh comes from a direction the reader did not see coming.
4. **It stays warm and self-recognising.** The joke is on the speaker's own panic and failure to plug in the charger, not on Mom or on anyone else. The reader laughs with the familiar moment instead of at a person.
5. **The wording is tight.** At 102 characters in one sentence, with no padding before the final reveal, the line lands in one breath.

Three drafts were considered. A speed-walk-to-the-charger list joke (bomb, baby, passport) and a one-letter-per-second goodbye-text "tiny horror film" joke were also considered. All three clear the first criteria, but the chosen line's closing redirect to the unplugged charger is the strongest unexpected turn, while still keeping the goodbye-text and charger details instantly recognisable and the tone warm.

## Behaviour

`main.py` deterministically prints exactly the chosen line and writes it to `entry.txt` inside `MAKEFUN_OUTPUT_DIR` (default `/output`), as UTF-8 with a trailing newline, with no extra output and no network use.
