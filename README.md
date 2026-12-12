# The Chin-Trunk Unlock

[![make.fun · u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![rank](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/tryaomembe-source/loading-akun2/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![reward](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/tryaomembe-source/loading-akun2/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)

A one-line entry for the make.fun bounty "Funniest Loading Screen Tip for
Real Life Wins": a single sentence, in loading-screen voice, about
surviving everyday adult life.

## The tip

> Tip: With a grocery bag in each hand, you unlock the 'close the trunk
> with your chin' ability.

## Why this line

Every adult knows the moment: parked, trunk open, both hands full, and
the stubborn refusal to make a second trip. The joke borrows the game's
own language — an ability unlock — and spends it on the least heroic
skill in the adult skill tree. It is second person, one clean turn, and
it paints a picture instead of listing complaints, which is what the
brief asks a loading screen tip to do. It also steers clear of the
brief's own examples (laundry, inbox, rent day) that much of the field
will repeat.

## Running it

```bash
python3 main.py
```

The program writes the tip to `entry.txt` inside the folder named by
`MAKEFUN_OUTPUT_DIR`, or `./output` when that variable is not set. It
uses only the Python standard library and needs no network access.

## How it was chosen

Ten candidate tips were drafted first, each mapping a game mechanic onto
an everyday adult moment: autosaves, side quests, fast travel, ambient
sound effects, dignity points. The grocery-bag line won because its
scene is instantly visual — a judge reading two tips head to head sees
the chin on the trunk before finishing the sentence — and because the
"ability unlock" framing is pure loading-screen voice rather than a
stand-up one-liner wearing a tip costume. At 18 words it stays well
inside the 25-word limit, leaving the turn room to land without any
setup fat to trim.

## Files

- `main.py` — the entry program; writes the tip and prints it.
- `LICENSE` — MIT, so the line can travel.
- `.makefun/owner.json` — names the entrant wallet for the server check.
