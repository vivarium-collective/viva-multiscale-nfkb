# Word list

Each word is defined in plain English. Where a word is used first in a chapter, the chapter defines it again.

**Adapter.** A small step that turns one piece's output into the input another piece needs. For example, occupancy
from the field.

**Apoptosis.** Programmed cell death: the cell is taken apart from inside, in an orderly way, and its outer membrane
stays intact.

**Caspase.** A protein-cutting enzyme. Caspases run apoptosis.

**Check.** A test that compares the model with an answer found another way (an oracle) and must be able to fail.

**Composite.** The whole model as one document: its pieces, and how numbers pass between them.

**Concentration.** The amount of a substance per unit of fluid. Here, TNF is measured in micromolar (µM).

**Cytokine.** A signalling protein that cells release to communicate. TNF is one.

**Death clock.** The number of fate-network units per second, written `k_time`. It sets how fast the death machinery
runs. Shown in the studies as minutes per unit.

**Diffusion.** The spreading of molecules from crowded places to sparse ones, because they move at random.

**Diffusion coefficient (D).** How fast a substance diffuses. For TNF, 100 µm²/s.

**Dissociation constant (K_d).** The concentration at which half of a receptor's sites are occupied. For TNF, 19
picomolar (0.000019 µM).

**Fate.** What happens to a cell in the end: survival, apoptosis or necrosis.

**Field.** The spread of TNF over space and time, in the fluid around the cell.

**IκBα.** An inhibitor protein. It holds NF-κB in the cytoplasm and carries it back out of the nucleus.

**IKK.** An enzyme complex. Activated by TNF, it destroys IκBα.

**Knocked out.** Switched off on purpose, here NF-κB's switch in the fate network. Used to test what NF-κB contributes.

**Micrometre (µm).** A thousandth of a millimetre.

**Necrosis.** Cell death from failure. The cell loses energy, swells and bursts, and its contents spill out. In the
model, NonACD (non-apoptotic cell death).

**Nuclear fraction (f).** The share of NF-κB that is free and inside the nucleus. Between 0 and 1.

**Nucleus.** The compartment of the cell that holds its DNA and where genes are switched on.

**Occupancy.** The fraction of receptors that are holding a TNF molecule at a given moment. Equal to c/(c + K_d).

**NF-κB.** A protein that switches genes on when it enters the nucleus. In the model, the source of survival signals.

**ODE (ordinary differential equation).** A model that gives the rate of change of each amount from the current
amounts. One input gives one smooth curve.

**Oracle.** An answer to a question obtained independently of the code being tested, used to check it.

**Receptor.** A protein on a cell's surface that catches a signal molecule and passes the signal inside.

**Species.** In the protein model, one molecule or combination of molecules whose amount is tracked.

**Stochastic.** Random. A stochastic model gives a probability, not one fixed answer.

**TNF (tumour necrosis factor).** A cytokine that starts the survival, apoptosis and necrosis race in a cell.

**Boolean network.** A network of switches, each on or off, with rules for when each should be on.

**Node.** One switch in a Boolean network.

**Rule.** The condition under which a node should be on, written in terms of other nodes.

**Simulation.** A computer run of a model, showing how it behaves over time.

**Survival.** In the fate network, the node for the protective programme: it is on when NF-κB's protective genes are
switched on. In the dose study, a cell counts as alive at 24 hours when it carries neither the apoptosis flag nor the
necrosis flag. The two are close, but they are not the same measure.

**Calzone unit.** The network's own unit of time. Its length in seconds is set by the death clock.

**Damped wave.** A rise and fall in which each swing is smaller than the last.

**Half-rise.** The time for a quantity to get halfway from its starting level to its first peak.

**Minutes per unit.** The number of minutes one Calzone unit lasts. The studies sweep this value.
