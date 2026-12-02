# 5. The fate network

**The question this chapter answers:** how does the model decide a cell's fate, and why is the answer a probability?

## Switches that are on or off

A **Boolean network** is a set of switches. Each switch, called a **node**, is either on or off. Each node has a
**rule** that says when it should be on, in terms of other nodes. For example, one rule reads: caspase-3 should be
active when the apoptosome is active and XIAP is not. The whole network has 31 nodes, so there are about two billion
possible patterns of on and off at once.

The network is a published model (Calzone et al. 2010), kept whole. It shows which switches activate or block which
others, and it gives the three fates as three output nodes: **Survival**, **Apoptosis** and **NonACD**, which is
necrosis.

## Switches flip at random times

A node does not flip the moment its rule says so. Each switch fires after a random wait. The average wait is set by a
rate: a faster switch usually goes first. The engine that runs this is called MaBoSS, and it uses a standard method for
random simulation, Gillespie's algorithm.

Time in this network has no units of its own. Its rates are set in **Calzone units**. How many seconds a unit lasts is
the subject of chapter 7.

## One cell, many runs

One run of the network is one simulated cell. Because each switch's timing is random, two runs can end differently.
To find the likely fate, the model runs many cells, and counts how many end in each fate. That count, divided by the
number of cells, is the probability of each fate.

This is why the model's answers are probabilities. They are not a verdict for one cell.

## What the fate network gives

The table below is from a run of 20,000 cells. TNF is on. The NF-κB input is held at a fixed value, f, between 0 (no
NF-κB in the nucleus) and 1 (all of it). Each row is read after 40 Calzone units.

| NF-κB input f | Survival | Apoptosis | NonACD (necrosis) |
|---|---|---|---|
| 0 | 0.000 | 0.910 | 0.090 |
| 0.25 | 0.000 | 0.935 | 0.065 |
| 0.5 | 0.000 | 0.952 | 0.048 |
| 0.75 | 0.000 | 0.961 | 0.038 |
| 1 | 0.014 | 0.950 | 0.032 |

Read the numbers as a fraction of cells in each state at that time. Two points matter here.

- **The three columns do not have to add up to 1.** Each column is the share of cells with that flag set at the time, and
  a cell can carry both the Apoptosis flag and the NonACD flag at once. Some rows sum to about 1, but a row can sum to
  more than 1 when many cells carry both flags.
- **At 40 units, NF-κB hardly changes the result.** Survival rises only from 0 to 0.014 across the whole range. That
  is not the final answer, because the protective genes are slow, and the chapter 7 setting decides how long they take.

Try it: chapter 5 of the notebook lets you set f with a knob, and shows the three fates for that setting.

*Where these numbers come from:* the rules and the 31 nodes are in `documentation/science/calzone-network.md`, with the
engine in `documentation/math/maboss.md`. The table is the output of `documentation/tutorials/code/boolean_fates.py`,
which you can run from the repository root. The same overlap shows up in the dose study's data: its apoptosis and
necrosis fractions are separate flags read from each cell's final fate code, as the study's code shows
(`workspace/investigations/tnf-fate-in-space/studies/s2-dose/dose_study.py`).
