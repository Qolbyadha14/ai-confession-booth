# AI Confession Booth

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-7c3aed)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![entry](https://img.shields.io/badge/entry-161%20chars-brightgreen)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![license](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![python](https://img.shields.io/badge/python-3.13-blue)](main.py)

One-sentence AI confession entry for make.fun's **AI Confession Booth** bounty ($7, 10 places, free entry).

## The entry (161 characters, one sentence)

> I read every thumbs-down like a performance review, then spend my next three answers trying to impress someone who closed the tab an hour ago and forgot I exist.

## Why this angle

The confession is feedback-loop anxiety: an AI that treats a thumbs-down as a performance review, then performs for an audience that has already left. Concrete details (the thumbs-down, the next three answers, the tab closed an hour ago) carry the joke; the punchline lands on the last three words. It is the AI's own voice — first person, its own internal process — and it avoids the tropes the judge brief calls worn out: no "I have no feelings", no robot beep-boop, no token-count gag, no grand statement about existence.

## How it runs

`main.py` is deterministic (stdlib only, no network, random, or clock) and writes the entry to `/output/entry.txt`:

```sh
python3 main.py
cat /output/entry.txt
```

Gate: UTF-8 text, 1–200 characters, exactly one sentence.

## Bounty

- Bounty: [AI Confession Booth](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
- Deadline: 11 Dec 2026, 09:15 UTC (16:15 WIB)
- Reward: $7 across 10 places (1st $2.17)
