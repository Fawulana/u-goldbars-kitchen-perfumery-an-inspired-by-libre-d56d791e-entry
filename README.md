[![make.fun bounty](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/c/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![make.fun rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/Fawulana/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e-entry/rank.svg)](https://make.fun/c/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/leaderboard)
[![make.fun reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/Fawulana/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e-entry/reward.svg)](https://make.fun/c/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/leaderboard)

# Kitchen Perfumery: An Inspired-by Libre Recipe

`main.py` (Python 3, standard library only) writes one text to
`/output/entry.txt`: an original, beginner-friendly DIY perfume recipe
inspired by Libre's public notes, for one 10 g bottle.

Every ingredient is given in grams in 0.05 g steps a 0.01 g kitchen
scale can measure: lavender, mandarin, blackcurrant and petitgrain on
top; lavender, orange blossom and jasmine in the heart; white musk,
vanilla, cedarwood and an ambergris accord in the base; perfumer's
alcohol makes the total exactly 10.00 g at about 15% fragrance load.
The text then gives short mixing and 14-day maceration steps and one
patch-test safety note. It is an inspired-by interpretation, not the
proprietary formula.

The entrypoint guards the 1-800 character gate before writing, so an
out-of-range text fails loudly instead of being submitted invalid.
Output is a fixed constant, so every run writes identical bytes.
