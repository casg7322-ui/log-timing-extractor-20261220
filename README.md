# Smallest Log Timing Extractor

[![make.fun · u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/casg7322-ui/log-timing-extractor-20261220/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/leaderboard)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/casg7322-ui/log-timing-extractor-20261220/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)

A 145-byte Python 3.13 program, golfed for size without losing correctness: it finds the single log file in `/input/`, extracts and sums every `took=<digits>ms` timing value it contains, and writes the exact integer total — no rounding, no trailing newline — to the matching `.out` file in `/output/`.

## Run

```sh
python3 main.py

Reads the single file in `/input/`, writes `/output/<id>.out`. Standard library only.
```

---
Built for make.fun. Join with my referral: https://make.fun/r/e0ar5hn0
