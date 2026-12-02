# 0. Meet TNF and NF-κB

**The question this chapter answers:** what are the two molecules the whole model is about, and what do they do?

Read this chapter first. Chapters 1 to 11 use TNF and NF-κB constantly, and each one assumes you know what they are.

## Some words first

A few words come up again and again, so here they are in one place. Each is also in the [word list](words).

- A **protein** is a long chain of smaller building blocks, folded into a shape. Proteins do most of the work in a cell:
  they carry messages, cut other molecules, and switch other genes on or off.
- A **gene** is a stretch of DNA that carries the instructions for making one protein. DNA is the cell's long-term
  store of instructions, kept in the **nucleus**, a compartment inside the cell.
- Making a protein from a gene takes two steps. **Transcription** copies the gene into a short messenger, a molecule
  of RNA. **Translation** reads that messenger and builds the protein from it.
- A **receptor** is a protein on the cell's surface. It catches a signal molecule from outside, and passes a message
  to the inside of the cell.

## TNF: a message between cells

**TNF** stands for tumour necrosis factor. It is a **cytokine**, a small signalling protein that cells release to
send messages to other cells. Immune cells release a lot of it during inflammation, which is the body's response to
injury or infection.

TNF works through a receptor called **TNFR1**, which sits on the surface of many cells. Here is what happens, step by
step:

1. TNF is released into the fluid between cells, and spreads outward from its source (chapter 3).
2. A TNF molecule has three identical parts, so it can grip up to three receptors at once.
3. When several receptors are pulled together into a cluster, the cluster starts a signal inside the cell.

The signal does not lead to one outcome. Depending on the cell and what else is going on, it can start the cell's
protective programme, which runs through NF-κB, or it can start the cell's death. That is why TNF is interesting, and
why the model needs to represent the race between the two (chapter 2).

Two numbers from the model matter here. TNF is measured as a concentration, in micromolar (µM), which is one millionth
of a mole per litre. How strongly a receptor holds TNF is measured by the dissociation constant, 19 picomolar, which is
0.000019 µM. At that strength, half of the receptors are holding TNF when the TNF level is 19 picomolar.

## NF-κB: a switch that reads genes

**NF-κB** is a protein whose full name is *nuclear factor kappa-light-chain-enhancer of activated B cells*. The name is
long, and it is never needed in full: the short form is what everyone uses. Its job is simple to state. **NF-κB is a
transcription factor**: a protein that binds to DNA and switches genes on.

It has a very specific target. The "κB" in its name is a short stretch of DNA that NF-κB recognises, and it switches on
the genes that carry that stretch next to them.

In a resting cell, NF-κB is held outside the nucleus. An inhibitor protein, **IκBα**, binds it and keeps it in the
cell's body, the **cytoplasm**. NF-κB cannot switch genes on from there.

When TNF arrives, the signal releases NF-κB:

1. The receptor's signal activates an enzyme complex called **IKK**.
2. IKK marks IκBα for destruction, and the inhibitor is destroyed.
3. Free NF-κB moves into the nucleus.
4. In the nucleus, NF-κB switches on a set of genes. Some of them make protective proteins, such as cFLIP and BCL2,
   which block the cell's death machinery. Others make IκBα and a protein called A20, which act as brakes on NF-κB
   itself.

So NF-κB is the cell's survival signal. Its protective genes must be transcribed and translated before the death
machinery finishes. That takes tens of minutes, which is why timing matters (chapter 2).

## What the model simplifies

In real cells, NF-κB is a family of related proteins that pair up, not one protein. The model treats all of them as one
species, called NF-κB, and follows how much of it is in the nucleus. That amount, the nuclear fraction f, is the number
the rest of the model reads (chapter 4).

## What to remember

- TNF is a cytokine: a signal that cells send, which reaches its target through the TNFR1 receptor.
- NF-κB is a transcription factor: a protein that moves into the nucleus and switches protective genes on.
- Whether a cell lives depends on the race between NF-κB's protective genes and the death machinery.

Try it: the notebook's chapter 0 lets you flip NF-κB between its resting and its active state, and shows the nuclear
fraction in each.

*Where these facts come from:* the description of TNF, its receptor and the three programmes is in
`documentation/science/biology.md`. The receptor's binding strength (19 picomolar) is from Grell et al. (1998), and TNF's
spreading rate from Wu et al. (2011); both are in `documentation/reference/bibliography.md`. The NF-κB steps come from the
published model of Lipniacki et al. (2004), in `documentation/science/lipniacki-model.md`, and from the review of the
NF-κB module by Hoffmann et al. (2002), also in the bibliography. The death-versus-survival timing is from Micheau and
Tschopp (2003) and Lee et al. (2016), in the same list.
