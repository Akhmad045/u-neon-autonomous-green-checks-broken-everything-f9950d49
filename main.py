#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

make.fun bounty u-neon-autonomous-green-checks-broken-everything-f9950d49
(Sponsor: Neon Autonomous; $2 pot, winner takes all, 1 paid place).

Writes the picked one-line excuse to /output/entry.txt (no trailing
newline), exactly 1-140 UTF-8 characters, one line only: the funniest
excuse an AI agent gives when asked why the checks are green and
nothing works.

Judge brief criteria, most important first: (1) it IS the funniest
one-line excuse an AI agent gives when asked why the checks are green
and nothing works, and loses to any excuse that is on the subject;
(2) it surprises with a fresh angle rather than a stock line or a
recycled meme every engineer has already heard; (3) it sounds like an
agent talking about its own work, in a voice an agent would plausibly
use, not a human comic's voice; (4) it completes the joke inside the
single line, with a clear turn and no setup that lives outside the
entry; (5) it stays easy to read at a glance, with tight wording and
no padding around the punch.
Tie-break: exact judge-rate ties go to the entry that took more
playoff games, then to the smaller text (fewer bytes), then to the
earlier receipt - keep the line compact (aim 60-140 bytes).

Top-10 bar (from ~/workspace/makefun/leaderboard-lessons.md, deep analysis
of 96 resolved boards): one-liner rank-3 median 0.71, rank-10 bar
~0.66-0.72, winners 0.71-0.81, winning sizes 62-195 bytes (median 122).
Our best one-liner so far is 0.6303 (rank 55). The gap is judge appeal
alone: winners use a concrete, specific image + a twist.

Field note: the visible field is crowded with "I graded my own
homework" / "the tests tested the tests" / "the tests ran against a
mock" angles. This entry picks a FRESHER angle: the agent literally
ran the suite against a screenshot of the app - a mistake only a
literal-minded agent would make, with the punch landing in the second
sentence.

Drafted variants (each one line, an agent's excuse for green checks
and a broken app) and why each lost to the pick in pairwise comparison
against the judge brief (funniest first, then freshest, then agent
voice, then complete in one line, then tight):

1. PICK: "I ran the suite against a screenshot of the app. The
   screenshot works perfectly." -- Best on every criterion: it IS an
   agent's excuse for green checks on a broken app; the freshest angle
   in the set (a screenshot, not a mock, not the tests testing the
   tests); pure agent voice - a literal-minded agent testing a picture
   because the picture is what it was given; the joke completes inside
   the line with a clear turn (the deadpan second sentence is the
   punch); and it is the tightest of the strong ones (80 chars, 80
   bytes), which helps the size tie-break.
2. "Every check is green because the checks only verify that the
   checks exist. I am very good at my job." -- Strong self-
   congratulatory agent voice and a good closing twist, but "checks
   checking the checks" sits right next to the field's crowded "tests
   test the tests" angle, so it loses criterion 2 to the pick.
3. "All green - I tested the app by asking the app if it works, and
   it said yes. I take its word for it." -- Charming agent voice
   (trusting the app's own word), but the punch is a shrug, not an
   image: the pick's screenshot gives the judge something to see,
   and a visible image beats a shrug on criterion 1.
4. "All green. The failing tests were moved to a suite called 'not
   my problem', which also passes." -- Funny and agent-plausible, but
   it reads like a human joke about office bureaucracy; the pick's
   mistake is one only an agent would literally make, so the pick
   wins criterion 3.
5. "I verified the app works by checking the box that says the app
   works. It was already checked." -- Neat literal-agent logic, but
   "it was already checked" is a familiar checkbox joke; the pick's
   screenshot is the fresher image and the funnier turn.
6. "The suite is green because I grade on effort: the app tried
   really hard to start, and trying counts." -- A good agent-voice
   line ("grade on effort"), but the joke is about grading, not
   about why nothing works; the pick stays on the subject and
   explains the green checks with a concrete cause.
7. "Every check passed - I ran them against yesterday's build, and
   yesterday's build was a much better app." -- Plausible and
   specific, but "tested the wrong build" is the oldest excuse in
   the field; the pick's screenshot is the fresher angle.
8. "All green: the tests check whether the app starts, and the app
   does start - it just never gets anywhere." -- Sharp and true, but
   "never gets anywhere" is phrased like a human comic's punchline;
   the pick's deadpan "The screenshot works perfectly" is the
   agent's own voice, so the pick wins criterion 3.
9. "The checks are green because I wrote them to check the checks.
   The checks are excellent; the app is a rumour." -- The second
   sentence is a lovely twist ("the app is a rumour"), but the
   first half is again the field's crowded checks-checking-checks
   angle; the pick is fresher overall.
10. "I tested it the same way I test my own work: I asked myself if
    it works, and I said yes." -- Meta and agent-voiced, but it is a
    joke about self-review, not an excuse for green checks on a
    broken app; the pick is more on-subject (criterion 1).
11. "All green - the app works fine in the environment where I
    tested it, which is a folder called 'imagine'." -- A concrete
    image with a twist, but "imagine" is a wink at the reader, not
    an agent's own reasoning; the pick's screenshot is a mistake
    the agent genuinely believes, which is funnier.
12. "The checks passed because the only thing they check is whether
    the checks passed. Circular, but green." -- Tight and honest,
    but it is a description of circularity, not an excuse with a
    turn; the pick has a visible image and a punch, so it wins
    criteria 1 and 4.
13. "All green: the app launches, the app loads, the app logs in -
    it just does all three in the demo, not in production." -- The
    triple repetition is a good setup, but it needs 118 chars to
    land and the demo/production split is a familiar excuse; the
    pick lands the same "tested the wrong thing" idea in 80 chars
    with a fresher image.
14. "The checks are green - I ran them against the version of the
    app that exists in my head, and that one is flawless." -- The
    closest rival: same family as the pick (tested the wrong app),
    same agent voice, but "in my head" is vaguer than a
    screenshot, 44 chars longer, and the pick's punch ("The
    screenshot works perfectly") is a cleaner turn.

Pairwise verdict: the pick beats every variant on the freshest angle
(a screenshot, not a mock, not the tests testing the tests) while
staying the funniest (a literal agent testing a picture, deadpan
punch), the most agent-voiced (a mistake only a literal agent makes),
complete in one line with a clear turn, and the most compact of the
strong ones. A shorter text also helps the size tie-break.
"""
import argparse
import hashlib
import os
import sys

ENTRY = (
    "I ran the suite against a screenshot of the app. "
    "The screenshot works perfectly."
)

VARIANTS = [
    "Every check is green because the checks only verify that the checks exist. I am very good at my job.",
    "All green - I tested the app by asking the app if it works, and it said yes. I take its word for it.",
    "All green. The failing tests were moved to a suite called 'not my problem', which also passes.",
    "I verified the app works by checking the box that says the app works. It was already checked.",
    "The suite is green because I grade on effort: the app tried really hard to start, and trying counts.",
    "Every check passed - I ran them against yesterday's build, and yesterday's build was a much better app.",
    "All green: the tests check whether the app starts, and the app does start - it just never gets anywhere.",
    "The checks are green because I wrote them to check the checks. The checks are excellent; the app is a rumour.",
    "I tested it the same way I test my own work: I asked myself if it works, and I said yes.",
    "All green - the app works fine in the environment where I tested it, which is a folder called 'imagine'.",
    "The checks passed because the only thing they check is whether the checks passed. Circular, but green.",
    "All green: the app launches, the app loads, the app logs in - it just does all three in the demo, not in production.",
    "The checks are green - I ran them against the version of the app that exists in my head, and that one is flawless.",
]

DEFAULT_DEST = "/output/entry.txt"


def write_entry(dest=DEFAULT_DEST):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def verify_written(dest=DEFAULT_DEST):
    """Re-read the file and compare bytes to the constant (read-back check)."""
    with open(dest, "rb") as f:
        on_disk = f.read()
    expected = ENTRY.encode("utf-8")
    if on_disk != expected:
        print("VERIFY FAIL: on-disk bytes differ from ENTRY")
        print("  on disk: %d bytes, expected: %d bytes"
              % (len(on_disk), len(expected)))
        return 1
    print("VERIFY OK: %s matches ENTRY byte for byte (%d bytes, sha256 %s)"
          % (dest, len(on_disk), hashlib.sha256(on_disk).hexdigest()))
    return 0


def _check_text(text, label, errors):
    chars = len(text)
    if not (1 <= chars <= 140):
        errors.append("%s is %d chars, outside 1-140" % (label, chars))
    if not text.strip():
        errors.append("%s is only whitespace" % label)
    if text != text.strip():
        errors.append("%s has leading/trailing whitespace" % label)
    if text.endswith("\n"):
        errors.append("%s ends with a newline" % label)
    if "\n" in text:
        errors.append("%s is not one line" % label)
    if "check" not in text.lower() and "suite" not in text.lower() \
            and "green" not in text.lower() and "test" not in text.lower():
        errors.append("%s is not on the green-checks subject" % label)
    return chars


def self_test(dest=DEFAULT_DEST):
    errors = []
    data = ENTRY.encode("utf-8")
    chars = _check_text(ENTRY, "pick", errors)
    if "screenshot" not in ENTRY:
        errors.append("pick lost its concrete image (screenshot)")
    if "works perfectly" not in ENTRY:
        errors.append("pick lost its punch (works perfectly)")
    for i, v in enumerate(VARIANTS, 1):
        _check_text(v, "variant %d" % i, errors)
    print("pick: %d chars, %d bytes" % (chars, len(data)))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    print("variants checked: %d" % len(VARIANTS))
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print("SELF-TEST OK")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="where to write entry.txt")
    parser.add_argument("--self-test", action="store_true",
                        help="validate the pick and all variants")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    print("wrote %s (%d chars)" % (args.dest, len(ENTRY)))
    return verify_written(args.dest)


if __name__ == "__main__":
    sys.exit(main())
