# The Bed's Excuse

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)
[![make.fun rank · WaterRainCat/bed-excuse-line](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/WaterRainCat/bed-excuse-line/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)
[![make.fun reward · WaterRainCat/bed-excuse-line](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/WaterRainCat/bed-excuse-line/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)

The funniest one-line excuse your bed gave for not letting you get up —
at most 280 characters, in the bed's own voice.

## The entry

> It's me, your bed: I've told Monday you died, the blanket's got you burrito-wrapped, and the pillow won't testify, so you're staying.

**133 characters** (gate: 1–280, single line, UTF-8).

## Why it works

- **The bed names itself immediately.** "It's me, your bed" puts the
  speaker in the room in four words — no setup, no ambiguity about
  whose excuse this is.
- **The excuse is a cover-up, not a plea.** The bed has already told
  Monday you died, so getting up would blow the story. That reversal —
  the bed protecting you by lying about your death — is the twist.
- **Concrete, physical bed detail.** A blanket that has you
  "burrito-wrapped" is something every reader can feel, and Monday
  dread is doing quiet work in the first clause.
- **The pillow is an accomplice.** "Won't testify" escalates the fraud
  into a conspiracy of bedding, in three words.
- **It ends on the refusal.** Three escalating beats, then the verdict:
  "so you're staying." The last words are the punchline, and the whole
  line reads in one breath at 133 of 280 characters.

The full brainstorm — ten candidate lines scored against the judging
criteria — is in [IDEA.md](IDEA.md).

## How to run

Requires Python 3 (standard library only, no dependencies).

```bash
python3 main.py
```

This validates the line (1–280 characters, single line, non-blank, no
leading/trailing whitespace, no control characters), writes it
atomically to `/output/entry.txt` with mode 0644, then reads the file
back and verifies the content matches exactly.

For local testing, point the output somewhere writable:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out-bedexcuse python3 main.py
cat /tmp/out-bedexcuse/entry.txt
```

Output:

```text
Wrote 133 characters to /tmp/out-bedexcuse/entry.txt
It's me, your bed: I've told Monday you died, the blanket's got you burrito-wrapped, and the pillow won't testify, so you're staying.
```

The program is deterministic: every run writes the same line.

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 WaterRainCat.
