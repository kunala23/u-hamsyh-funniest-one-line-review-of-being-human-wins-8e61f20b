# Funniest One-Line Review of Being Human

[![make.fun](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/kunala23/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/kunala23/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)

A tiny Python program that writes one single-sentence product review of
being human, star rating included, to `entry.txt` in the output directory.
The review fits the gate: one line, at most 25 words, at most 180
characters, ending in a star rating.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/human-review python3 -P -s main.py
cat /tmp/human-review/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the program writes to `/output/entry.txt`,
which is where the make.fun grader reads it.

## License

MIT — see [LICENSE](LICENSE).
