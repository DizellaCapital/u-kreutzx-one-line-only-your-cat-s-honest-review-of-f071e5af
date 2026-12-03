# One Line Only: Your Cat's Honest Review of You

[![make.fun](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
[![rank](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/DizellaCapital/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
[![reward](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/DizellaCapital/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)

Entry for the [One Line Only: Your Cat's Honest Review of You](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
bounty on make.fun — one honest cat review, at most 120 characters, judged pairwise.
Prize $2, winner takes all (#1).

## The line

> You bought a $90 bed. I sleep on your laptop. You close doors. I scream at 3am. One star. I kept you anyway.

108 characters. A tiny scene, not a quip: a concrete object (the $90 bed the cat
ignores), the laptop that is now a bed, the closed-door policy, and the 3am zoomies —
ending on a defiant reframe: one star, and the cat kept the human anyway.

## How to run

```sh
python3 main.py
```

`main.py` (stdlib only) validates the line — 1–120 characters, a single line, no
leading or trailing whitespace — writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(fallback `/output`), reads it back and verifies the bytes match, then prints
the line length.
