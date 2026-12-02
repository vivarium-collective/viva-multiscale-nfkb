# 1. The big picture

**The question this chapter answers:** what does this model do, in one sitting?

## The question

Cells in the body can meet TNF, a signalling protein that immune cells release during inflammation. When TNF reaches a
cell, the cell faces a choice. It can keep living, or it can die.

The model asks two things. For one cell, and a given amount of TNF arriving in a given way, how likely is each outcome?
And how does that answer change when the TNF is stronger, weaker, nearer or later?

## Three scales, three pieces

The model is built from three pieces. Each works at a different scale, meaning a different size of space and speed of
change.

| Scale | What it covers | What it holds | How it is simulated |
|---|---|---|---|
| Outside the cell | The fluid around the cell, a 200 micrometre box | How much TNF is at each spot | A **field**: TNF spreading out and thinning over space and time |
| Inside the cell | The cell's signalling proteins | How much of each protein is present, which changes smoothly | **Equations** that give the rate of change of each amount |
| The cell's fate | The decisions the cell makes | Which switches are on and which are off | A **network** of switches, run many times at random |

A micrometre (µm) is a thousandth of a millimetre. The model's cell is about 18 µm across.

## How the pieces pass numbers along

1. The field gives the amount of TNF at the cell's surface.
2. That amount sets how many of the cell's TNF receptors are occupied (holding a TNF molecule).
3. The occupied receptors drive the protein model inside the cell.
4. That model gives **NF-κB's nuclear fraction**: the share of all NF-κB that is free and inside the nucleus, where genes
   are switched on. This, with the TNF occupancy from step 2, is what the fate network reads.
5. The fate network gives the share of simulated cells in each outcome.

In the model as it is built, numbers pass one way only. The fate network does not change the field or the protein model.

## What to remember

- Three pieces, at three scales, passing numbers along one way.
- The answer is the share of simulated cells with each of three fates switched on. It is not a single prediction for one cell.
- Each piece is a simplified version of published work. Where a number is an approximation, the chapter that uses it says so.

Try it: chapter 1 of the notebook plays NF-κB's nuclear fraction over two hours in one slider (see {doc}`run-the-notebook`).

*Where these numbers come from:* the scale and time table in `documentation/science/scales.md`; the diagram in
`documentation/design/architecture.md`. Cell size: the radius of 9 µm comes from the BioNumbers database, entry 108905
(NIH/3T3 cells, 18 µm across), as cited in `documentation/design/spatial.md`.
