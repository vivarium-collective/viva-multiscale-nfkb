# 10. Talking it through

**The question this chapter answers:** how do I explain this model to a colleague, and what will they ask?

## The one-minute version

A cell can meet TNF, an inflammatory signal. TNF reaching its receptors starts a race between three outcomes: survival,
through the protective protein NF-κB; apoptosis, orderly self-destruction; and necrosis, bursting. The model follows that
race in three pieces: how TNF spreads through the fluid around the cell, how proteins respond inside the cell, and a
network of on-and-off switches that gives the fate. It reports the share of simulated cells in each fate. It does not
yet match experiments in which cells with working NF-κB mostly survive TNF.

## The five-minute version

Add three things. First, how TNF arrives: it spreads from a source, so a distant cell gets less, and later. Second, how
NF-κB behaves: it rises and falls in waves that shrink each time, with a first peak about 24 minutes after a full dose.
Third, the death clock: the fate network has no set length of time, and no single setting fits both the protein timing
and the death timing. So the studies sweep the clock across a range.

Then the results. Under constant TNF, too many cells die. Survival falls as the dose rises. In this model NF-κB saves few
cells, by either count. A distant pulse matches a fading bath of the same dose in most comparisons, with a small extra
survival near the larger pulses.

## Questions you will probably get

**Is this the real biology?** No. It is a simplified model built from published parts. Where it departs from
experiments, we say so (chapter 9).

**Why are the answers shares over many cells?** Each switch in the fate network flips at a random time, so one run is one
random cell. Across many runs, the share in each fate is the nearest thing the model gives to a probability for one cell.

**Why does the death clock matter so much?** The protective genes and the death machinery race each other. The clock sets
how fast the death machinery runs, so changing the clock changes who wins.

**Is the 3-D case modelled?** No. The field is a flat, two-dimensional slice. Real tissue is three-dimensional, so
distances and times in the model are a guide, not a measurement.

**What does the model leave out?** It follows one cell at a time, with no interaction between cells, and each published
part is simplified. Chapter 11 points to the roadmap, which lists what is planned.

**How do you know the code is right?** Each piece is checked against an independent answer, and each check has a broken
copy that must fail (chapter 8). That shows the code computes what it was designed to. It does not show the design
matches biology.

## What to say when you do not know

"That is open in the model. Here is what we do know, and here is how we would find out." The open questions are in
chapter 9.

## What to remember

- Keep the one-minute version in your head, and the five-minute version ready.
- Say what the model does not show before someone asks.

Try it: chapter 10 of the notebook asks you to put five sentences of the model's story in order, from the field to the clock.

*Where these numbers come from:* every number in this chapter is in chapters 2 to 9, and each of those chapters gives its
source.
