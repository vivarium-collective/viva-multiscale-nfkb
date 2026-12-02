# 9. What we found

**The question this chapter answers:** what has the model shown so far, and what has it not shown?

These are four results, each from the model's own runs. Each is a statement about the model. None is yet a statement
about a real cell in a real body.

## 1. Under constant TNF, too many cells die

With TNF held constant at its maximum, every receptor occupied, the model lets NF-κB protect at most about 12 cells in
100, however fast the death clock is set. In laboratory experiments, cells with working NF-κB mostly survive TNF alone.
The model does not yet reproduce that. This gap is the main open problem.

## 2. Why the gap exists

In the fate network, the death signal starts two steps from the receptor. The protective signal, from NF-κB, starts four
steps away. Active caspase-8, a death enzyme, also shuts down NF-κB's route. So the death switch is closer to the
receptor, and it wins the race more often.

Letting NF-κB switch on with the protein model's own timing helps a little, but most cells still die. That change was not
adopted, and the gap is left open rather than tuned away.

## 3. The more TNF, the fewer cells survive

The dose study held cells in a uniform bath of TNF at a set occupancy, from 0.5% up to 100%, and counted cells alive after
one day, with NF-κB working and with it blocked.

- At 0.5% occupancy, between 93 and 99 cells in 100 are alive after a day, depending on the clock.
- At 100% occupancy, none are alive on the fastest clock. On the slowest clock about 24 in 100 are alive with NF-κB
  working, and about 14 in 100 without it.
- Blocking NF-κB costs at most about 10 cells in 100, and only at the highest doses on the slowest clock.

So survival falls steadily as the dose rises, and NF-κB saves few cells in this model.

## 4. Distance matters mostly through dose

The distance study placed cells 100 µm, 300 µm and 1 mm from a pulse of TNF, at three pulse sizes. It compared each
cell with a uniform bath that gave the same peak TNF and the same dose, but without the arrival delay or the shape of
the pulse.

- In 41 of the 54 comparisons, survival matches the bath within 5 cells in 100. That includes every cell 1 mm away.
- Near the larger pulses, cells survive a little more than in the bath, by 3 to 7 cells in 100. So the pulse's timing
  protects slightly where exposure is strong. Whether the delay or the shape is responsible is still open.
- Cells without NF-κB show the same lean, a little weaker.

## What is still open

- Why the model's cells die more often than real cells do under constant TNF (result 1).
- Whether the delay or the shape of a pulse is responsible for the small extra survival (result 4).
- How long one Calzone unit lasts in real time (chapter 7). Every survival number here depends on that choice.
- How the arrival of the TNF front lines up with NF-κB's peaks, which is the next question to study.

Try it: chapter 9 of the notebook has a grid of dose and clock, and a switch that blocks NF-κB, to show the survival curve
for each.

*Where these numbers come from:* the four results are in `documentation/findings.md`. The dose study's data is
`workspace/investigations/tnf-fate-in-space/studies/s2-dose/data/dose.json`, and the distance study's data is in
`workspace/investigations/tnf-fate-in-space/studies/s3-distance/data/distance.json`. The model's account of the gap is in
`documentation/design/validation.md`. The design and the reasoning of each study are in `documentation/design/studies.md`.
