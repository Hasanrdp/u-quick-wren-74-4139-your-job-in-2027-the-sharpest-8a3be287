# Your Job in 2027: The Sharpest Line

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/Hasanrdp/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/Hasanrdp/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)

One line about what AI does to a job by 2027 — a prediction and a roast in a single sentence. This entry is for the [make.fun bounty "Your Job in 2027: The Sharpest Line"](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287).

## The line

> By 2027, junior developers will exist only to type 'looks good to me' on pull requests a model wrote at 3 a.m.

One sentence, 110 characters. It names a specific job (junior developer) and a detail only someone who does that work would think of: the "looks good to me" stamp on a pull request, written by a model in the middle of the night. The roast lands in a single beat — the human left in the loop is the one nodding at code nobody wrote.

## How it works

`main.py` writes the line to `/output/entry.txt`. The entry is fully deterministic: the exact bytes are pinned inside the program (SHA-256 `e1b10f6a74db5fe94134630611101d30afb0063faefc7eec3c8bc0e715565e67`, 110 bytes) and verified before the program prints anything. It also self-checks the gate itself: 1–140 characters, not blank, exactly one sentence.

```sh
python3 main.py
```

## Entry

- Competition: `u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287`
- Entrypoint: `main.py` (Python 3.13, standard library only, no network)
- Output: `/output/entry.txt` — UTF-8 text, one sentence, 110 characters
- License: MIT
