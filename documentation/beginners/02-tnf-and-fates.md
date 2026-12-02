# 2. TNF and cell fate

**The question this chapter answers:** what does TNF do to a cell, and what are the cell's possible fates?

If the words TNF, receptor or NF-κB are new, chapter 0 introduces them from the beginning.

## What TNF is

Tumour necrosis factor (TNF) is a **cytokine**: a signalling protein that cells release to talk to each other. Immune
cells release it during inflammation. It spreads through the fluid between cells.

A cell listens for TNF through **receptors**: proteins on its surface that catch a signal molecule and pass it on. The
receptor in this model is TNFR1. A single TNF molecule has three identical parts, so it can bind up to three receptors at
once. When receptors are held together in a cluster, that cluster starts the signal inside the cell.

## One signal, three possible fates

Binding TNF does not decide the cell's fate. It sets off competing processes: a protective one, through NF-κB, and two
kinds of death.

1. **Survival.** A chain of relay proteins ends at **NF-κB**, a protein that switches genes on when it enters the
   nucleus. NF-κB switches on protective genes, such as cFLIP and BCL2, which block the cell's self-destruction.
2. **Apoptosis.** This is programmed cell death, carried out in an orderly way. The receptor can form a complex that
   activates a family of protein-cutting enzymes called **caspases**. They take the cell apart from inside while its
   outer membrane stays intact. Neighbouring cells then clear the pieces, with little inflammation.
3. **Necrosis.** This is cell death from failure. When the caspase route is blocked, a different relay builds up
   reactive oxygen, chemically aggressive molecules that damage the cell's parts. The cell loses its energy supply,
   swells and bursts, spilling its contents. The spill causes
   inflammation. In the model this is called **NonACD**, for non-apoptotic cell death.

Apoptosis and necrosis differ in how the cell dies: apoptosis takes the cell apart quietly, and necrosis breaks it open.

## What decides the winner

Timing and amount. The race is between the protective genes and the death machinery. The protective genes must be made
before the death machinery finishes. Making a protein from a gene takes tens of minutes. In the model, whether a cell
survives depends on how strongly and how soon NF-κB enters the nucleus, and that depends on how much TNF reached the
receptors, and when.

## What to remember

- TNF is a signal. Its receptors turn it into three competing processes.
- Survival, apoptosis and necrosis are the three fates the model tracks.
- The race is one of timing and amount, not of one switch.

Try it: chapter 2 of the notebook has a quiz where you put the signal's steps in order.

*Where these numbers come from:* the chain of steps and the "tens of minutes" figure are in
`documentation/science/biology.md`. The full list of switches in the fate network is in
`documentation/science/calzone-network.md`. The published sources are in `documentation/reference/bibliography.md`.
