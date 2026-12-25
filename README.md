# Cafe Allergen Matrix — guest book, day 1 of 3

[![make.fun · u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)
[![rank](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/johnson007385/keep-shop-open-three-days/rank.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)
[![reward](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/johnson007385/keep-shop-open-three-days/reward.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)

A small shop with one product: turning a cafe menu and its recipe
sheets into a clear allergen matrix, with anything missing flagged
instead of papered over. This repository holds the day-one page of
the shop's guest book.

Today's visitor was Nora, asking about Dolores, who runs the café
on Harbour Street and keeps her soup recipe pencilled on the back
of an envelope. The answer she took away: handwritten sheets are
included in the same price, envelope and all — and where a sheet
does not name an allergen, the matrix says so plainly rather than
promising a dish is safe. Nora comes back tomorrow; so does the
shop, for day two of three.

## Running it

```sh
python3 main.py
```

That writes the guest-book page to `/output/entry.txt`. The script
is deterministic and uses only the Python standard library: no
network, no clock, no randomness, so every run produces the same
916 characters.
