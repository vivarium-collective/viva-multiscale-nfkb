# 4. NF-κB waves

**The question this chapter answers:** what happens inside the cell once TNF binds, and why does NF-κB rise and fall in
waves?

If NF-κB itself is new to you, read chapter 0 first: it explains what the protein is and what it does in a cell.

## The model inside the cell

Inside the cell, the model follows amounts of about a dozen signalling molecules over time. Each molecule, or
combination of molecules, is called a **species**. A **reaction** turns some species into others, and runs at a rate
set by how many of its ingredients are present. The model's rules give the rate of change of every species. Solving
those rules gives smooth curves for each one. This kind of model is called an **ordinary differential equation (ODE)**
model.

Nothing in it is random. One TNF input gives one curve. The model has two compartments: the **cytoplasm**, the body of
the cell, and the **nucleus**, which holds the DNA. The cytoplasm holds about five times the volume of the nucleus.

## At rest

In a resting cell, NF-κB is held in the cytoplasm by its inhibitor, **IκBα**. About 98.7% of NF-κB is bound to it.
The **nuclear fraction**, written f, is the share of NF-κB that is free and inside the nucleus. At rest it is 0.0077,
under 1%.

## When TNF arrives

1. The receptor activates an enzyme complex called **IKK**.
2. Active IKK destroys IκBα.
3. Once IκBα is gone, NF-κB is free, and it moves into the nucleus.
4. In the nucleus, NF-κB switches on genes. Two of them make IκBα and a protein called **A20**.

Those two proteins are the model's brakes, and they are what make NF-κB come in waves.

- New IκBα goes into the nucleus, binds NF-κB and carries it back out.
- A20 switches off IKK.

Both brakes work only after the genes are switched on and the proteins are made. They act late, so NF-κB overshoots,
is pushed back down, and rises again more weakly. This is a **damped wave**: each swing is smaller than the one before.

## The numbers

Under TNF at its maximum, with every receptor occupied, the model gives these values for f:

| Time after TNF arrives | f, the nuclear fraction |
|---|---|
| At arrival | 0.0077 |
| 23.7 minutes | 0.933, the first peak |
| About 65 to 100 minutes | below 0.1 |
| 2 hours 15 minutes | 0.43, a second, smaller peak |
| 2, 3, 4 and 5 hours | 0.35, 0.21, 0.32 and 0.27 |
| About 6 hours | 0.28, close to settled |

Between the peaks, the waves come about every 100 minutes. Three more measures of the wave:

- NF-κB reaches halfway to its first peak in about 5.6 minutes (337 seconds).
- Its oscillation repeats about every 100 minutes (98 to 102 minutes in the model).
- The target protein A20 reaches halfway to its first peak about 35 minutes after NF-κB does.

## What to remember

- The protein model has no randomness: one input, one curve.
- f is the share of NF-κB in the nucleus, and it is the signal the fate network reads.
- Feedback from IκBα and A20 makes NF-κB rise in damped waves, with a first peak near 24 minutes.

Try it: chapter 4 of the notebook sets TNF between zero and its maximum, and plays the wave in time.

*Where these numbers come from:* the species, reactions and the table of f over time are in
`documentation/science/lipniacki-model.md`, generated from the published model's file. The half-rise, the 100-minute
period and the 35-minute delay are in `documentation/science/scales.md` and `documentation/design/time.md`. The
half-rise is measured from the starting level to the first peak. The model
is Lipniacki et al. (2004), BioModels entry BIOMD0000000786.
