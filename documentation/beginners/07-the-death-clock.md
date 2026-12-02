# 7. The death clock

**The question this chapter answers:** the fate network runs in Calzone units, not seconds. How long is one unit, and
does the answer depend on it?

## The unknown setting

The fate network has no units of time. Its rates are relative. So the model must choose how many seconds one unit lasts.
The model calls this the **death clock**, and writes it as `k_time`: the number of Calzone units per second. The
**minutes per unit** shown in the studies is the same thing, turned into minutes for each unit.

This choice is the hardest one in the model, because it sets who wins the race. A slow clock slows the death
machinery while the protective genes keep their speed, so they get time to act. A fast clock lets the death machinery
finish first.

## Why no single value is enough

Two sources of timing disagree.

- If the fate network's gene speed is matched to the protein model's gene speed, one unit comes out at about 2 minutes.
  Then half the cells that will die would be dead by about 18 minutes. Published work on cells treated with
  interferon-γ, a second inflammatory signal that makes them more sensitive to TNF, describes TNF-driven death over many
  hours (Lee et al. 2016). So that fit looks too fast.
- If one unit is set to about an hour, half the cells that will die are dead by about 8.6 hours, which is plausible. But
  the protective genes would then take about 16.6 hours, against the protein model's 35 minutes. NF-κB could never
  protect the cell in time.

No single speed fits both. So the studies do not pick one. They sweep the clock across a range, and report how the
answer changes.

## What changes as the clock changes

The table below runs the fate network for eight hours. NF-κB is held at the protein model's value at 414 seconds after
TNF, and TNF is on. Dead cells stay dead.

| Minutes per unit | Survival | Apoptosis | NonACD (necrosis) |
|---|---|---|---|
| 0.5 (fast clock) | 0.000 | 0.991 | 0.018 |
| 2 | 0.000 | 0.968 | 0.066 |
| 10 | 0.000 | 0.874 | 0.243 |
| 30 | 0.024 | 0.683 | 0.394 |
| 120 (slow clock) | 0.122 | 0.019 | 0.075 |

On a fast clock, nearly every cell dies by apoptosis within the eight hours. On a slow clock, more cells survive, and
necrosis takes a larger share. The reason is in the rule above: the protective genes run at a fixed speed in real
seconds, so a slower clock slows the death machinery but not the genes, and the protective genes get the head start.

As in chapter 5, the three columns are each a share of cells with that flag set, and they overlap. So they do not add
to one.

Try it: chapter 7 of the notebook lets you choose the minutes per unit from a list of five values, and shows the same
three fates for each.

*Where these numbers come from:* the death-clock reasoning is in `documentation/design/time.md`, including the
two-timescale conflict and the decision to sweep the clock rather than fix it. The table is the output of
`documentation/tutorials/code/death_clock_sweep.py`, which you can run from the repository root. The 414-second
reference point is in `documentation/science/lipniacki-model.md`.
