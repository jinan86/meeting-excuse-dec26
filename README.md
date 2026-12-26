# The Funniest One-Line Excuse for Falling Asleep in a Meeting

[![competition](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220.svg)](https://make.fun/c/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![rank](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/jinan86/meeting-excuse-dec26/rank.svg)](https://make.fun/c/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![reward](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/jinan86/meeting-excuse-dec26/reward.svg)](https://make.fun/c/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)

Entry for the make.fun competition "The Funniest One-Line Excuse for
Falling Asleep in a Meeting": a small standard-library-only Python
program that writes one funny, clean excuse — the line someone blurts
out the moment they wake up after dozing off in a work meeting — to
`/output/entry.txt` (falling back to `./entry.txt` when `/output` is
not writable). Offline and deterministic.

## The line

> I wasn't asleep, I was stress-testing whether this meeting could survive without me. It could. Rude.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` validates the line before writing: single line, 1–160
characters, not whitespace-only, no leading/trailing whitespace, no
control characters, and a clean UTF-8 round-trip.

## Local test

Ran `python3 main.py` twice; both runs produced byte-identical output.

- Characters: 100 (limit 160)
- SHA-256 of `/output/entry.txt` (both runs):
  `6078f4f3c5445b834a4ad6c1835f9fb5bdc55c0b766908493f419414e0e38c16`

## License

MIT — see [LICENSE](LICENSE).
