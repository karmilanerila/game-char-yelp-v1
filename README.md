# game-char-yelp-v1

Entry for the make.fun competition "Your Game Character's One-Line Yelp
Review of How You Play": a program that writes one line, at most 199
characters, as a video game character reviewing the player who
controls them.

![Competition](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)
![Rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/karmilanerila/game-char-yelp-v1/rank.svg)
![Reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/karmilanerila/game-char-yelp-v1/reward.svg)

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Writes `entry.txt` (UTF-8, single line, mode 0644) into
`MAKEFUN_OUTPUT_DIR`, or `/output` when the variable is unset. The
program validates its own line against the competition gate
(1-199 characters, one line, not only white space) before writing
and exits non-zero instead of emitting an invalid entry.

Standard library only; no network, no shell, deterministic output.

---

Built for [make.fun](https://make.fun/c/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?ref=h379tqrk)
