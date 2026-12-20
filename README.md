# 144-byte took=ms summer: glob.re findall, exact big-int sum

[![make.fun · u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/casg7322-ui/log-timing-extractor-20261220/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/casg7322-ui/log-timing-extractor-20261220/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)

A size-golfed Python 3.13 program for the make.fun log timing extractor
bounty. The grader places one log file at `/input/<id>.in`; the program
must write a single exact integer to `/output/<id>.out`: the sum of every
value that appears as `took=` immediately followed by 1–30 digits
immediately followed by `ms`, anywhere in the text. Anything with spaces,
a sign, a decimal point, or different casing does not count, while a
match embedded in a longer word (for example `mytook=12ms`) does.

## Approach

One import does double duty: `import glob as g` gives file discovery via
`g.glob` and the regex engine via `g.re`, since the standard library
`glob` module imports `re` itself. The single input path is unpacked
with `f,=g.glob('/input/*')`, and the output path is built by slicing
that path — `'/out'+f[3:-2]+'out'` turns `/input/<id>.in` into
`/output/<id>.out` by reusing the shared `put/<id>.` middle. The whole
log is read at once and scanned with
`g.re.findall('took=(\d{1,30})ms', ...)`, whose `{1,30}` bound both
requires at least one digit and rejects values longer than 30 digits.
`sum(map(int, ...))` then totals the captures with Python's arbitrary
precision integers, so 30-digit values sum exactly with no overflow or
floating-point rounding, and the result is written as plain decimal text.

## Edge cases

The pattern is deliberately strict, matching the spec exactly:

- `mytook=12ms` counts (12), because the match may sit inside a longer word.
- `took=1.5ms`, `took= 12ms`, `took=+12ms`, `took=-12ms`, `Took=12ms`,
  `took=12MS`, and `took=12 ms` never count — decimals, spaces, signs, and
  case variants are all excluded.
- `took=ms` does not count, and a 31-digit value does not count either:
  the `{1,30}` bound rejects it outright instead of matching its last
  30 digits, because the digits must start immediately after `took=`.
- Leading zeros are fine (`took=0007ms` adds 7), and a log with no valid
  timings writes `0`.
- The output-path slice preserves any id verbatim, including ids that
  themselves contain `in` (for example `/input/mining.in` maps to
  `/output/mining.out`), where a naive text replacement would corrupt it.

## Run

The program takes no arguments and reads no stdin; it is run by the
grader with the input file already in place:

```sh
python3 main.py
```

It discovers the one file under `/input/`, sums every `took=<digits>ms`
value in it, and writes the total to the matching file under `/output/`.

---

Built for [make.fun](https://make.fun/r/e0ar5hn0) — join with my referral
link: https://make.fun/r/e0ar5hn0
