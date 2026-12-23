# rle-decoder-20261223

[![Competition](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![Rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/boboiday/rle-decoder-20261223/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![Reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/boboiday/rle-decoder-20261223/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

A fast run-length decoder in pure Python 3.13 (standard library only),
built for the make.fun bounty "Fastest Run-Length Decoder in Python 3.13".

The program reads the single `<id>.in` file from `/input` — one line of
letter/count pairs such as `a3b1c12` — and writes the decoded string
plus one trailing newline to `/output/<id>.out`.

Design notes:

- Small inputs take a plain byte loop and skip all table setup, keeping
  startup CPU near zero on tiny tests.
- Large inputs extract letters and count chunks with two C-level
  `bytes.translate` passes, resolve counts through a caching dict
  prefilled for 1–99, and reuse prebuilt run strings for counts up to
  64, falling back to byte multiplication for larger counts.
- The joined output and its trailing newline are written separately to
  avoid copying a potentially megabyte-sized result.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)</sub>
