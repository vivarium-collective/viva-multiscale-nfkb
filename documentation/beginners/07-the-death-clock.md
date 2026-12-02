# 7. The death clock

**The question this chapter answers:** the fate network runs in Calzone units, not seconds. How long is one unit, and
does the answer depend on it?

## The unknown setting

The fate network has no seconds of its own. Its rates are relative, so the model must choose how many minutes one
**Calzone unit** lasts. The number of units per second is written `k_time`, and the model calls this the **death clock**.
The studies show it as **minutes per unit**, which is the same setting turned into minutes.

The choice matters because the death machinery and the protective genes race each other, and they run on different
clocks. The genes keep a fixed speed in real time (see below). A longer unit slows the death machinery in real time, so
the genes get a larger head start.

## Why no single value is enough

There were two ways to set the genes' speed. Both were worked through.

- **Genes on the same clock.** If the genes' speed in units is matched to the protein model's gene speed, one unit comes
  out at about 2 minutes. Then half the cells that will die would be dead by about 18 minutes. Published work on cells
  made more sensitive to TNF by interferon-γ, an inflammatory signal, describes TNF-driven death over many hours (Lee et
  al. 2016). So that fit looks too fast. And if one unit is set to about an hour, death comes at about 8.6 hours, which is
  plausible, but the protective genes would then take about 16.6 hours, against the protein model's 35 minutes. NF-κB
  could never protect the cell in time.
- **Genes fixed in real time (the choice).** The gene step keeps the protein model's speed, a half-time of 35 minutes,
  whatever the clock. The clock then sets only how fast the death machinery runs. Because the right death speed is not
  known, the studies sweep the clock over a range and report how the answer changes.

## What changes as the clock changes

The table runs the fate network for eight hours. NF-κB is held at one fixed level, f = 0.563, which is the protein
model's value 414 seconds after TNF arrives. TNF is on, and a dead cell stays dead.

| Minutes per unit | Survival | Apoptosis | NonACD (necrosis) |
|---|---|---|---|
| 0.5 (fast clock) | 0.000 | 0.991 | 0.018 |
| 2 | 0.000 | 0.968 | 0.066 |
| 10 | 0.000 | 0.874 | 0.243 |
| 30 | 0.024 | 0.683 | 0.394 |
| 120 (slow clock) | 0.122 | 0.019 | 0.075 |

Read it this way:

- On a fast clock, nearly every cell dies by apoptosis within the eight hours.
- The necrosis share is largest in the middle of the range: 0.394 at 30 minutes per unit.
- On the slowest clock, the three shares add to only 0.216. Since the shares can overlap, at least 78 cells in 100 have
  none of the three nodes on after eight hours.

As in chapter 5, each column is the share of cells with that node on.

## What to remember

- One Calzone unit has no set length. The death clock says how many minutes it lasts.
- The protective genes keep their real-time speed, so the clock mainly changes how fast the death machinery runs.
- Because the right death speed is not known, the studies sweep the clock and report how the answer changes.

Try it: chapter 7 of the notebook lets you choose the minutes per unit from a list of five values, and shows the same
three fates for each. The dose study uses 30, 60 and 120.

*Where these numbers come from:* the two-timescale reasoning, and the decisions to anchor the genes to real time and to
sweep the death clock, are in `documentation/design/time.md` (decisions 15 and 16). The table is the output of
`documentation/tutorials/code/death_clock_sweep.py`, which you can run from the repository root. The value f = 0.563 and
its 414-second reference point are described in `documentation/design/coupling.md`.
