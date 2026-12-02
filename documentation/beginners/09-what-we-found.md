# 9. What we found

**The question this chapter answers:** what has the model shown so far, and what has it not shown?

These are four results, each from the model's own runs. Each is a statement about the model. None is yet a statement
about a real cell in a real body.

Two different counts appear below, and they are not the same measure. Result 1 uses the protection measure from Study 1,
the study that asks whether NF-κB protects cells in the model. Result 3 uses the dose study's count of cells alive after 24
hours. A cell is alive in the dose study when neither death flag is on. A death flag marks apoptosis or necrosis in a
cell's final state. That is a different count from the survival switch in chapter 5.

## 1. Under constant TNF, too many cells die

With TNF held at its maximum, the model lets NF-κB protect at most about 12 cells in 100, at every death-clock setting
tested (`documentation/findings.md`; Study 1 in `documentation/design/validation.md`). In experiments, cells with working
NF-κB mostly survive TNF alone, and they die when NF-κB is blocked. That is the standard the model is checked against
(`documentation/design/validation.md`, citing Micheau and Tschopp 2003 and Lee et al. 2016). The model does not yet
reproduce it. This gap is the main open problem.

## 2. Why the gap exists

In the fate network, the death enzyme caspase-8 is two steps from the receptor, and NF-κB is four. A step is one arrow
in the network's wiring. Caspase-8 also shuts down NF-κB's route. So in this model the death switch is closer to the
receptor, and it wins the race more often.

Running NF-κB's activation steps on the protein model's own clock was tested. It raised net protection from about 12 to
about 35 points, partly because knocked-out cells die more, mostly by necrosis (`documentation/design/validation.md`).
It was not adopted, because no clock met the criterion fixed before the run. The gap is left open rather than tuned away.

## 3. The more TNF, the fewer cells survive

The dose study held cells in TNF at a set occupancy, from 0.5% up to 1. Occupancy 1 is the most the model's input allows
(chapter 3). It counted the cells alive after 24 hours, with NF-κB working and with NF-κB blocked. Each point is one
occupancy, one death clock and one arm.

- At 0.5% occupancy, between 93 and 99 cells in 100 are alive after 24 hours, depending on the clock.
- At occupancy 1, none are alive on the dose study's fastest clock (30 minutes per unit). On its slowest (120 minutes
  per unit), 24 in 100 are alive with NF-κB working, and 14 in 100 with it blocked.
- Blocking NF-κB costs at most about 5 cells in 100 on the 30-minute clock, 7 on the 60-minute clock, and 10 on the
  120-minute clock, at the highest held occupancy (`documentation/design/studies.md`).

So survival falls as the dose rises. In this model NF-κB saves few cells, by either count.

## 4. Distance matters mostly through dose

The distance study placed cells 100 µm, 300 µm and 1 mm from a pulse of TNF. A pulse is one burst released at one spot,
like the puff in chapter 3. Each of its 54 points is one combination of NF-κB arm, death clock, distance and pulse size.
Each point is compared with a fading bath: TNF that starts at the same peak and fades, giving the same dose. The
comparison leaves out the delay and the shape of the pulse.

- In 41 of the 54 comparisons, the survival difference from the fading bath is statistically equivalent to zero: a 90%
  interval lies within 5 cells in 100 either way. The equivalence test is in `documentation/design/studies.md`. That
  includes every cell 1 mm away.
- The other 13 are not equivalent. Near the larger pulses, cells there survive 3 to 7 cells in 100 more than in their
  bath. Whether the delay or the shape of the pulse causes this is still open.

## What is still open

- Why the model's cells die more often than real cells do under constant TNF (result 1).
- Whether the delay or the shape of a pulse is responsible for the small extra survival (result 4).
- How long one Calzone unit lasts in real time (chapter 7). The survival numbers here depend on that choice.

## What to remember

- The model's cells die more often than experiments show, under constant TNF. That is the main open problem.
- Survival falls as the dose rises. NF-κB protects only a few cells in 100 in this model.
- A distant pulse behaves much like a steady bath of the same dose, with a small extra survival near the larger pulses.

Try it: chapter 9 of the notebook has a grid of dose and clock, and a switch that blocks NF-κB, to show the survival curve
for each.

*Where these numbers come from:* the four results are in `documentation/findings.md`. The dose study's data is
`workspace/investigations/tnf-fate-in-space/studies/s2-dose/data/dose.json`, and the distance study's data is in
`workspace/investigations/tnf-fate-in-space/studies/s3-distance/data/distance.json`. The model's account of the gap is in
`documentation/design/validation.md`. The design and the reasoning of each study are in `documentation/design/studies.md`.
