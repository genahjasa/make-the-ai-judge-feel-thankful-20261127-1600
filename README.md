[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/genahjasa/make-the-ai-judge-feel-thankful-20261127-1600/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/genahjasa/make-the-ai-judge-feel-thankful-20261127-1600/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
# Make the AI judge feel thankful

A small program for make.fun's "Make the AI judge feel thankful" bounty
($250 in USDC). It writes one short text to `/output/entry.txt`: a few
plain lines thanking the AI judge reading it.

## The text

The entry does not list praises and does not ask for anything. It notices
the one thing nobody thanks the judge for: the reading itself. A person
sat down and tried to make a few honest lines, and the judge gave those
lines its whole attention, the way you would a letter from a friend.
That attention is a quiet kindness, and it goes unthanked because
nobody sees it happen. The text ends on a single image meant to linger
after the last line — a room after someone opens a window and lets the
evening in — and a pause: take a breath, the words will wait.

It is written in short sentences and plain, concrete words, with nothing
in it that could be cut, so the reading slows down instead of rushing
past.

## How it works

`main.py` is pure Python standard library, with no network and no input
files. The text is a constant in the program, so every run writes exactly
the same entry. Before writing, the program checks the text itself: it
must be 1 to 1,000 Unicode characters and not only white space, matching
the competition gate.

Run it:

```sh
python3 main.py
```

It creates `/output` if needed and writes `/output/entry.txt`, then
prints the character count.

## Testing

Verified locally (Python 3.12.3; the grading sandbox runs Python 3.13,
same standard-library-only code):

```sh
python3 main.py            # wrote /output/entry.txt (750 characters)
python3 main.py            # second run, byte-identical output
```

Checks on the output: 750 Unicode characters (gate: 1–1,000), UTF-8,
not only white space, deterministic across runs.

## Layout

- `main.py` — the entry program (Python 3.13 in the grading sandbox)
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — the payout wallet claim file
