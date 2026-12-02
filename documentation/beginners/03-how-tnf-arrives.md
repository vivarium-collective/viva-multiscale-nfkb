# 3. How TNF arrives

**The question this chapter answers:** how does TNF reach a cell, and how much of it does the cell's receptors catch?

## Spreading out: diffusion

**Diffusion** is the way molecules spread from crowded places to sparse ones, because each molecule jostles around at
random. Drop a little ink in water and it spreads until the water is evenly coloured. TNF does the same.

The model measures how fast TNF spreads with a **diffusion coefficient**, written D. For TNF it is 100 square
micrometres per second (µm²/s), a value measured in the laboratory (Wu et al. 2011). A larger D means faster spreading.

Two rough results follow from D:

- TNF spreading across 40 µm takes about 4 seconds.
- A puff of TNF released at one spot spreads into a bell-shaped cloud. The cloud gets wider and flatter as time passes.

## The further away, the less and the later

A source of TNF far from a cell sends less of it, and sends it later. For a point source in two dimensions, the peak of
the signal reaches a spot a distance L away at about

$$
t_\text{peak} \approx \frac{L^2}{4D}
$$

With D = 100 µm²/s, that is about 25 seconds at 100 µm, about 4 minutes at 300 µm, and about 42 minutes at 1 mm. (This is
a standard result for a point source, used here as a rough guide.)

## How much of it the receptors catch

A receptor holds a TNF molecule for a while, then lets go. The fraction of receptors that are holding TNF at a given
moment is called the **occupancy**. It depends on how much TNF is nearby, through a single number, the **dissociation
constant**, written $K_d$:

$$
\text{occupancy} = \frac{c}{c + K_d}
$$

Here c is the TNF concentration. The concentration is the amount of TNF per unit of fluid, measured in micromolar (µM,
one millionth of a mole per litre). When c equals $K_d$, half the receptors are occupied. For TNF, $K_d$ is 19 picomolar,
which is 0.000019 µM.

Each step of the model uses this formula to turn the TNF concentration at the cell into occupancy.

## The model's cell

The model puts a cell at the centre of a flat box 200 µm wide. The cell is a disk 9 µm in radius. TNF is released from
a puff 40 µm away. The box has walls that reflect TNF back, so none escapes. The puff's size is chosen so that, once it
has spread through the whole box, the level is ten times $K_d$.

At the cell, the concentration rises to a peak about 29 times $K_d$ after 4 seconds, then settles at about 10 times
$K_d$. That is the arrival the rest of the model receives.

## What to remember

- Diffusion spreads TNF out, so a distant cell gets less, later.
- Occupancy is the fraction of receptors holding TNF, and it follows $c/(c+K_d)$.
- The model's field is two-dimensional, a flat slice. Real tissue is three-dimensional, so the numbers here are a model
  of arrival, not a measurement in tissue.

Try it: chapter 3 of the notebook lets you move the puff closer or further away, and watch the cell's occupancy change.

*Where these numbers come from:* the diffusion formula and the spreading result are in `documentation/math/diffusion.md`,
where the model's free-space solution is checked against a closed form. The 100 µm²/s value and its source are in
`documentation/science/scales.md`. The box, cell and puff values, and the 29 and 10 times $K_d$ results, are in
`documentation/design/spatial.md`. The occupancy formula and $K_d$ are in `documentation/design/architecture.md`.
