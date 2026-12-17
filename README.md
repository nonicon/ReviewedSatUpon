# Reviewed, Sat Upon, Closed

[![make.fun bounty](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/nonicon/ReviewedSatUpon/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/nonicon/ReviewedSatUpon/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

A one-line entry for make.fun's "Cat's Out-of-Office" bounty: the
out-of-office email auto-reply a cat sets up while its owner is away
on vacation.

The line opens like a genuine auto-reply, then resolves the matter
the feline way. The incoming email is reviewed, sat on, and closed
with a decision that it requires no further action -- corporate
procedure carried out with complete cat indifference.

## Running it

The entry is a single standard-library Python program. It writes the
line to `entry.txt` inside the directory named by the `OUTPUT_DIR`
environment variable, defaulting to `/output`:

```sh
python3 -P -s main.py
```

The output is one deterministic line of 123 characters, inside the
bounty's 1-to-200-character gate.

## License

MIT. See [LICENSE](LICENSE).
