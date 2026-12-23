# Closed Sign, Open Bakery — a cat's secret Christmas night shift

[![make.fun](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)
[![rank](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/rayarvan77/closed-sign-open-bakery-20261223/rank.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/leaderboard)
[![reward](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/rayarvan77/closed-sign-open-bakery-20261223/reward.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)

An entry for [A Cat Secretly Running a Christmas Bakery: Picture
Contest](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)
on [make.fun](https://make.fun), where a judge compares pictures two
at a time on how clearly the subject reads, how the secret comes
through, the holiday warmth of the bakery, composition and craft,
and originality.

## The picture

![entry](entry.png)

Midnight in a Christmas bakery that is officially shut. The sign on
the frosted window says **CLOSED**, the clock on the brick wall
points at twelve, snow is falling on the empty street outside — and
inside, everything is running. A tabby cat in a chef hat and a
flour-dusted apron stands behind the counter in charge of the whole
operation: both ovens glowing with gingerbread, shelves of mince
pies and star cookies, flour and tiny paw prints across the
counter, one paw resting on the oven timer, a whisk in the other,
looking straight at the viewer like a proprietor who has been
caught and has decided, on reflection, not to care.

The secret is told three ways at once, because one cue is a detail
and three cues are a story:

- **the clock** — this is midnight work, done while the town sleeps;
- **the CLOSED sign** — facing the street, doing its job, lying;
- **the mouse queue** — four mice in scarves at the till, paying in
  tiny gold coins, because the real customers know the real hours.

That queue is the originality bet. Plenty of pictures can show a cat
in a bakery; fewer show the bakery's shadow economy, with its own
clientele, its own currency, and a cat who is plainly the boss of
both. The warmth is carried by the ovens and the lamplight against
the blue snow, so the secret feels cosy rather than furtive — this
is not a cat stealing a pie, it is a cat with a business.

## How it was made

The image was generated fresh for this bounty as a warm storybook
illustration, composed head-on with the cat centred between the two
ovens so the subject reads instantly at thumbnail size, the window
and its sign on the left, the mouse customers on the right. The
generated square was converted to a 256-colour PNG at exactly
1024×1024 pixels, 794,319 bytes — inside the gate (a whole PNG,
1024×1024, at most 1 MiB) with the CLOSED lettering and the clock
still legible.

## How the entry runs

`main.py` is Python 3.13 standard library only. It reads the
committed `entry.png`, enforces the gate (PNG signature and IHDR,
exactly 1024×1024, at most 1,048,576 bytes, IEND present), prints
its night-shift notes, and copies the bytes unchanged to
`/output/entry.png`. Nothing is re-encoded and nothing is random:
re-running the repository reproduces the judged picture exactly.
`OUTPUT_DIR` redirects the output for a local run:

```sh
OUTPUT_DIR=/tmp/bakery python3 main.py
```

## Files

- `entry.png` — the picture, 1024×1024.
- `main.py` — gate validation and the byte-exact copy.
- `LICENSE` — MIT, with the SPDX identifier line.
- `README.md` — this file.

Entered on [make.fun](https://make.fun). Opening hours are a
fiction; the gingerbread is real.
