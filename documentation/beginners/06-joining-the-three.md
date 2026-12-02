# 6. Joining the three

**The question this chapter answers:** how do the field, the protein model and the fate network work as one model?

## One owner for each number

Each number in the model is worked out by exactly one piece. Another piece may read it, but only the owner writes it.
The rule has a reason: if two pieces both computed NF-κB, they could give two answers, and the model would have no
way to say which is right.

Where one piece's output has to become another piece's input, a small translating part sits between them. It is
called an **adapter**. For example, the field gives an amount of TNF, and an adapter turns it into occupancy.

## The chain, from TNF to fate

1. The field gives the TNF concentration at the cell's surface.
2. An occupancy adapter turns that concentration into occupancy, using $c/(c+K_d)$ from chapter 3.
3. Occupancy goes to the protein model as its TNF input, and to the fate network as the chance that its TNF switch is on.
4. The protein model gives NF-κB's nuclear fraction, f, from the five species that carry NF-κB: three in the cytoplasm
   and two in the nucleus (chapter 4).
5. An adapter turns f into the chance that the fate network's NF-κB switch is on, and the chance it is off.
6. The fate network gives the probability of each fate.

## Pieces at different speeds

The three pieces do not work at the same speed. The field and the protein model run in seconds. The fate network runs
in its own Calzone units, which are not seconds, and whose length in seconds is set by the death clock (chapter 7).

So the pieces do not talk continuously. They exchange numbers every **30 seconds**. TNF that arrives between two
exchanges reaches the other pieces at the next exchange.

## Gene speed, measured from the protein model

The fate network has a reaction that stands for making a protein from a gene, and that reaction's speed is not a free
guess. It is set from the protein model, so the two pieces agree on gene speed in real time. The rule is simple: the
reaction's half-time (the time for half of the protein to be made) is set equal to the 35-minute gap between when NF-κB and when its target protein A20 each reach half of their
first peak in the protein model (chapter 4). That gives a rate of about 0.00033 per second.

## What flows back

In the model as built, nothing flows back from the fate network to the other two pieces. The fate network is a readout.
A feedback path from fate to the protein model is planned, but not built.

## What to remember

- Each number has one owner. Adapters translate between pieces.
- The chain runs from TNF in the field, through occupancy and NF-κB, to the fate probabilities.
- The pieces exchange numbers every 30 seconds, and nothing flows back yet.

Try it: chapter 6 of the notebook runs one real simulation of the whole chain and shows each number along the way.

*Where these numbers come from:* the chain and the adapters are in `documentation/design/architecture.md`. The 30-second
interval is in `documentation/design/decisions.md` and `documentation/design/composite-primer.md`. The gene-speed rule, with its formula, is in
`documentation/design/time.md` and in the dataset's anchor file
(`workspace/datasets/calzone2010_cellfate/processed/transcription_anchor.json`). The feedback path is marked as a candidate, not built, in
`documentation/design/coupling.md`.
