"""One Line: The Funniest Excuse for Being Late — one-line entry.

Variants considered (12-20 generated, scored on two beats + twist,
exact numbers, system defeating itself, deadpan specificity):
alarm-notification snoozing itself, maps rerouting through a road
that only exists in the app, elevator holding a meeting on all 14
floors, badge reader rejecting me for being too early, train delay
announcement causing the delay, smartwatch counting 4,000 steps
looking for keys already in hand, meeting-link waiting room where
the host waits for me, car software update demanding a rating
before starting, toddler pressing the crosswalk button 31 times,
GPS recalculating until we are both lost, door code in an email
behind office Wi-Fi, 12-minute safety video about not being late.

Winner: the CAPTCHA line. The system built to prove you are human
makes you late proving the traffic lights stopping you are real —
self-defeating, concrete artifact, exact number (22 minutes),
deadpan, one joke in two seconds, within the 1-200 character gate.
"""

import os

LINE = (
    "Sorry I'm late — I spent 22 minutes proving to a CAPTCHA "
    "that the traffic lights I was stuck at were traffic lights."
)


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
