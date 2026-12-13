# makefun-wallet-yelp-1213
[![make.fun · u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/theo1603/makefun-wallet-yelp-1213/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/theo1603/makefun-wallet-yelp-1213/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

A worn-out wallet finally gets to review the person who keeps emptying it — one line, one star, and a Tuesday itemised down to the last bad purchase:

> ★☆☆☆☆ Six years in his back pocket, seams shot. Payday: stuffed. Tuesday: $14 gas-station sushi, $49 gym he ghosts, 2 a.m. 'investment' sneakers. Now I hold lint, an expired coupon, and a grudge.

## Run

```bash
python3 main.py
```

The script (Python standard library only, no network) validates that the review is a single line of at most 199 characters, writes it with a trailing newline to `/output/entry.txt` (falling back to `./output/entry.txt` when `/output` is not writable), and reads the file back byte for byte to confirm it matches. Output is deterministic: every run produces the identical file.
