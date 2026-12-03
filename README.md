# One Line That Earns the Click for FastHan

[![make.fun](https://make.fun/badge/u-rainaaprilia-one-line-that-earns-the-click-for-69c66ff9)](https://make.fun/c/u-rainaaprilia-one-line-that-earns-the-click-for-69c66ff9)
[![entry](https://make.fun/badge/u-rainaaprilia-one-line-that-earns-the-click-for-69c66ff9/entry)](https://make.fun/c/u-rainaaprilia-one-line-that-earns-the-click-for-69c66ff9)
[![bounty](https://make.fun/badge/u-rainaaprilia-one-line-that-earns-the-click-for-69c66ff9/bounty)](https://make.fun/c/u-rainaaprilia-one-line-that-earns-the-click-for-69c66ff9)

One line of copy whose only job is to make a reader click
[fasthan.com](https://fasthan.com) and try one of its free PDF or image
tools — no signup needed.

## The line

> Your PDF won't email and your photo's the wrong size — fasthan.com merges, shrinks and converts them in seconds, free, no signup.

It names the reader's exact frustration (a PDF too big to send, a photo
the wrong size), names the concrete payoff (merge, shrink, convert in
seconds), and states the offer plainly: free, no signup.

## How it works

`main.py` (pure Python standard library) holds the line as a constant,
validates it (1–200 characters, single line, no leading/trailing
whitespace, valid UTF-8), writes it atomically to `/output/entry.txt`
(temp file in the same directory + `os.replace`), sets mode `0644`,
then reads it back and verifies byte-for-byte equality and the mode.

```sh
python3 main.py
```

Bounty: https://make.fun/c/u-rainaaprilia-one-line-that-earns-the-click-for-69c66ff9
