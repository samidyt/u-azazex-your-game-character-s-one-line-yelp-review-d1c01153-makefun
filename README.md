# Your Game Character's One-Line Yelp Review of How You Play

[![make.fun](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/c/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/samidyt/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153-makefun/rank.svg)](https://make.fun/c/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/samidyt/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153-makefun/reward.svg)](https://make.fun/c/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

make.fun bounty entry — a program that writes one line (1–199 chars) to
`/output/entry.txt`: a Yelp-style review written by a video game character,
rating the player who controls them.

## Run

```sh
python3 main.py
```

## The entry

> 1 star. My hero respawns into the same trap for the 47th time, blames the lag, then rage-quits mid-boss fight. I died 47 times. He learned nothing. Would not respawn again.

172 characters, one line. The hero has died 47 times in the same trap while
the player blames the lag and rage-quits mid-boss — and the hero is done
respawning for him.

Verified locally: `python3 main.py` writes exactly this line to
`/output/entry.txt` (1 line, 172 chars, valid UTF-8, non-whitespace) — the
kit ships no local grader binary; the gate is a sealed server-side scorer,
so the program self-checks the same conditions before writing.

## How it works

`main.py` assembles the review from its beats (rating, the concrete habit,
the body count, the verdict), checks the result against the gate
(1–199 chars, UTF-8, not only whitespace), then writes it to
`/output/entry.txt`.

## Bounty

- Competition: https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153
- Deadline: Mon 14 Dec 2026 06:50 WIB
- Prize pool: $2 across 10 places
