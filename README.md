# Funniest CAPTCHA One-Liner

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/AndryXSad/funniest-captcha-one-liner-20261208/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/AndryXSad/funniest-captcha-one-liner-20261208/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

Entry for the make.fun competition
[Funniest CAPTCHA One-Liner](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
(`u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15`).

## The line

> Please select every square with a traffic light. Take your time. I have already decided you are a robot, but the paperwork says I must ask.

One line (139 characters) spoken by the CAPTCHA itself: a polite
instruction, then the machine admits it has already decided the human
is a robot and is only asking because the paperwork says it must.
Suspicion, a tiny bit of power, fake politeness.

## How it works

`main.py` (Python standard library only) writes that single line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), with no
trailing newline. The output is deterministic: two runs in clean
directories produce byte-identical files.
