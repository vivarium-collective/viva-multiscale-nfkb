# Word list

Each word is defined in plain English. Where a word is used first in a chapter, the chapter defines it again.

**Adapter.** A small step that turns one piece's output into the input another piece needs. For example, occupancy
from the field.

**Apoptosis.** Programmed cell death: the cell is taken apart from inside, in an orderly way, and its outer membrane
stays intact.

**Boolean network.** A network of switches, each on or off, with rules for when each should be on.

**Caspase.** A protein-cutting enzyme. Caspases run apoptosis.

**Check.** A test that compares the model with an answer found another way (an oracle) and must be able to fail.

**Calzone unit.** The network's own unit of time. Its length in seconds is set by the death clock.

**Composite.** The whole model as one document: its pieces, and how numbers pass between them.

**Concentration.** The amount of a substance per unit of fluid. Here, TNF is measured in micromolar (µM).

**Cytokine.** A signalling protein that cells release to send messages to other cells. TNF is one.

**Cytoplasm.** The body of the cell, outside the nucleus.

**Damped wave.** A rise and fall in which each swing is smaller than the last.

**Death clock.** The number of fate-network units per second, written `k_time`. It sets how fast the death machinery
runs. Shown in the studies as minutes per unit.

**Diffusion.** The spreading of molecules from crowded places to sparse ones, because they move at random.

**Diffusion coefficient (D).** How fast a substance diffuses. For TNF, 100 square micrometres per second.

**DNA.** The long molecule that stores a cell's instructions, kept in the nucleus. Genes are stretches of DNA.

**Dissociation constant (K_d).** The concentration at which half of a receptor's sites are occupied. For TNF, 19
picomolar (0.000019 µM).

**Fate.** What happens to a cell in the end: survival, apoptosis or necrosis.

**Field.** The spread of TNF over space and time, in the fluid around the cell.

**Gene.** A stretch of DNA that carries the instructions for making one protein.

**Half-rise.** The time for a quantity to get halfway from its starting level to its first peak.

**IκBα.** An inhibitor protein. It holds NF-κB in the cytoplasm and carries it back out of the nucleus.

**IKK.** An enzyme complex. Activated by TNF, it marks IκBα for destruction.

**Knocked out.** Switched off on purpose, here NF-κB's switch in the fate network. Used to test what NF-κB contributes.

**Messenger RNA.** A short copy of a gene, made during transcription and read during translation to build a protein.

**Micrometre (µm).** A thousandth of a millimetre.

**Minutes per unit.** The number of minutes one Calzone unit lasts. The studies sweep this value.

**Necrosis.** Cell death from failure. The cell loses energy, swells and bursts, and its contents spill out. In the
model, NonACD (non-apoptotic cell death).

**Node.** One switch in a Boolean network.

**NF-κB.** A transcription factor: a protein that moves into the nucleus and switches protective genes on. In the model,
the source of survival signals. Its full name is nuclear factor kappa-light-chain-enhancer of activated B cells.

**Nuclear fraction (f).** The share of NF-κB that is free and inside the nucleus. Between 0 and 1.

**Nucleus.** The compartment of the cell that holds its DNA and where genes are switched on.

**Occupancy.** The fraction of receptors that are holding a TNF molecule at a given moment. Equal to c/(c + K_d).

**ODE (ordinary differential equation).** A model that gives the rate of change of each amount from the current
amounts. One input gives one smooth curve.

**Oracle.** An answer to a question obtained independently of the code being tested, used to check it.

**Protein.** A long chain of building blocks, folded into a shape. Proteins do most of the work in a cell.

**Receptor.** A protein on a cell's surface that catches a signal molecule and passes the signal inside.

**Rule.** The condition under which a node should be on, written in terms of other nodes.

**Simulation.** A computer run of a model, showing how it behaves over time.

**Species.** In the protein model, one molecule or combination of molecules whose amount is tracked.

**Stochastic.** Random. A stochastic model gives a probability, not one fixed answer.

**Survival.** In the fate network, the node for the protective programme: it is on when NF-κB's protective genes are
switched on. In the dose study, a cell counts as alive at 24 hours when it carries neither the apoptosis flag nor the
necrosis flag. The two are close, but they are not the same measure.

**TNF (tumour necrosis factor).** A cytokine that starts the survival, apoptosis and necrosis race in a cell.

**Transcription.** Copying a gene's DNA into a messenger RNA.

**Transcription factor.** A protein that binds to DNA and switches genes on or off. NF-κB is one.

**Translation.** Reading a messenger RNA and building the protein it describes.

**Trimer.** A complex of three identical parts. TNF is a trimer, so one molecule can grip up to three receptors.
