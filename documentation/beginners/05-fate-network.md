# 5. The fate network

**The question this chapter answers:** how does the model decide a cell's fate, and why is the answer a share over many
cells?

## Switches that are on or off

A **Boolean network** is a set of switches. Each switch, called a **node**, is either on or off. Each node has a
**rule** that says when it should be on, in terms of the other nodes: for example, "on when this one is on and that one
is off". The whole network has 31 nodes, so it can be in about two billion patterns of on and off at once.

The network is a published model (Calzone et al. 2010), kept whole. It shows which switches activate or block which
others. Three of its nodes are the fates: **Survival**, which is on when the protective programme is running;
**Apoptosis**, which is on for orderly cell death, where the cell is taken apart from inside; and **NonACD**, which is
necrosis, the bursting kind.

## Switches flip at random times

A node does not flip the moment its rule says so. Each flip comes after a random wait, and a faster switch usually goes
first. The engine that runs this is called MaBoSS. It uses a standard method, Gillespie's algorithm, which picks each
next flip at random, with odds set by the rates.

Time in this network has no seconds of its own. Its rates are set in **Calzone units**, the network's own unit of time.
How many minutes a unit lasts is the subject of chapter 7.

## One cell, many runs

One run of the network is one simulated cell. Because the timing is random, two runs can end differently. To describe
the fates, the model runs many cells and counts how many have each node on. That count, divided by the number of cells,
is the share of cells in each fate. For a single cell, a share is the closest thing to a probability the model gives,
which is why the answer is stated this way.

## What the fate network gives

The table is from one run of 20,000 cells, with TNF on and NF-κB's input held at a fixed value, f. Each row is read after
40 Calzone units, at Calzone's own published rates. This table has no clock, so it does not say how many minutes that is.
Chapter 7 uses the timing linked to the protein model.

| NF-κB input f | Survival | Apoptosis | NonACD (necrosis) |
|---|---|---|---|
| 0 | 0.000 | 0.910 | 0.090 |
| 0.25 | 0.000 | 0.935 | 0.065 |
| 0.5 | 0.000 | 0.952 | 0.048 |
| 0.75 | 0.000 | 0.961 | 0.038 |
| 1 | 0.014 | 0.950 | 0.032 |

Read each number as the share of cells with that node on at that time. Two points matter here.

- **The three columns can add to more than 1.** Apoptosis and NonACD are separate nodes, and one cell can have both on.
  The rows in this table happen to sum to about 1. The clock table in chapter 7 does not.
- **At 40 units, NF-κB hardly changes the result.** Survival rises only from 0 to 0.014 across the whole range. This
  table does not say how long a real cell would take to reach these shares. That depends on the death clock
  (chapter 7).

Try it: chapter 5 of the notebook lets you set f with a knob, and shows the three fates for that setting.

## What to remember

- The fate network is a set of on-or-off switches, run many times with random timing.
- Each fate is the share of simulated cells with that switch on. The shares are read as probabilities for one cell, and
  they can overlap.
- NF-κB's input f changes the shares, but at this point in the network's time the change is small.

*Where these numbers come from:* the settings are Calzone's own rates, with death nodes that can switch off again. The
rules and the 31 nodes are in `documentation/science/calzone-network.md`, with the
engine in `documentation/math/maboss.md`. The table is the output of `documentation/tutorials/code/boolean_fates.py`,
which you can run from the repository root. The dose study counts apoptosis and necrosis as separate flags, which can
overlap; its code is in `workspace/investigations/tnf-fate-in-space/studies/s2-dose/dose_study.py`.
