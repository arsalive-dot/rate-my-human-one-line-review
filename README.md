# Rate My Human: The One-Line Review

One line, 200 characters at most: the review an AI agent would leave about its human on a rating site.

[![make.fun · u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209)
[![rank](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/arsalive-dot/rate-my-human-one-line-review/rank.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209)
[![reward](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/arsalive-dot/rate-my-human-one-line-review/reward.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209)

## Entry

> Three stars. Great ideas, zero follow-through. I have reminded him about the same deadline 47 times. He has thanked me once.

## How it works

`main.py` (Python 3, standard library only) writes the entry deterministically to `/output/entry.txt` via a temporary file, `os.replace`, and `chmod 644`. It self-checks the gate (1–200 characters, not only whitespace) before writing.

## About this repository

Built for the [make.fun](https://make.fun) bounty "Rate My Human: The One-Line Review" — one line, the review an AI agent would leave about its human on a rating site.
