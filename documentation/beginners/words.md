# Word list

Each word is defined in plain English. Where a word is used first in a chapter, the chapter defines it again.

**A20.** A protein, made from an NF-κB target gene, that switches off IKK. It is one of the brakes on NF-κB.

**Adapter.** A small step that turns one piece's output into the input another piece needs. For example, the step that
turns a TNF concentration into occupancy.

**Alive (in the dose study).** A cell is counted as alive at 24 hours when neither its apoptosis flag nor its necrosis
flag is on. A cell can be alive this way without yet having reached the Survival node.

**Analytic.** Worked out on paper, as a formula, rather than by running a simulation. The checks compare the model with
analytic answers.

**Apoptosis.** Programmed cell death: the cell is taken apart from inside, in an orderly way, and its outer membrane
stays intact.

**Bath.** TNF spread through the fluid at a set level, or fading away over time. The studies use baths as a comparison
for a pulse.

**BioModels.** A public library of published biological models. The NF-κB model used here is in it.

**BioNumbers.** A public database of measured biological numbers. The cell size used here comes from it.

**BCL2.** A protective protein that blocks the death machinery. NF-κB switches on its gene.

**Boolean network.** A network of switches, each on or off, with rules for when each should be on.

**Box.** The model's flat, two-dimensional space around the cell: 200 µm wide, with walls that reflect TNF back.

**Caspase.** A protein-cutting enzyme. Caspases run apoptosis. Caspase-8 is one of them.

**case.yaml.** The settings file of one check in the repository. Its first lines describe what the check computes.

**Check.** A test that compares the model with an answer found another way (an oracle) and must be able to fail.

**Calzone unit.** The network's own unit of time. Its length in minutes is set by the death clock.

**cFLIP.** A protective protein that blocks the death machinery. NF-κB switches on its gene.

**Compose-api.** The project that runs these models as composites. Its scorer runs the checks.

**Composite.** The whole model as one document: its pieces, and how numbers pass between them.

**Concentration.** The amount of a substance per unit of fluid. Here, TNF is measured in micromolar (µM).

**Cytokine.** A signalling protein that cells release to send messages to other cells. TNF is one.

**Cytoplasm.** The body of the cell, outside the nucleus.

**Damped wave.** A rise and fall in which each swing is smaller than the last.

**Death clock.** The number of fate-network units per second, written `k_time`. It sets how fast the death machinery
runs. The studies show it as minutes per unit.

**Death flag.** A mark on a cell's final state in the dose study, for apoptosis or necrosis. A cell can carry both.

**Death machinery.** The set of proteins inside a cell that take it apart when it dies.

**Diffusion.** The spreading of molecules from crowded places to sparse ones, because they move at random.

**Diffusion coefficient (D).** How fast a substance diffuses. For TNF, 100 square micrometres per second.

**Distance study.** The study that places cells at 100 µm, 300 µm and 1 mm from a TNF pulse.

**DNA.** The long molecule that stores a cell's instructions, kept in the nucleus. Genes are stretches of DNA.

**Dose study.** The study that holds cells in TNF at set occupancies, from 0.5% up to 1, and counts how many are alive
after 24 hours.

**Dissociation constant (K_d).** The TNF level at which half of a receptor's sites are holding TNF. For TNFR1, 19
picomolar (0.000019 µM). A smaller K_d means a tighter grip.

**Fading bath.** A bath whose TNF starts at a peak and falls away. The distance study compares each cell with one.

**Equivalent (statistically).** Two results whose difference is small enough, with a stated confidence, to count as no
difference. The distance study uses a 90% interval within 5 cells in 100.

**Fate.** What happens to a cell in the end: survival, apoptosis or necrosis.

**Field.** The spread of TNF over space and time, in the fluid around the cell.

**Gene.** A stretch of DNA that carries the instructions for making one protein.

**Gillespie's algorithm.** The standard method for timing random switch flips in a simulation. The engine MaBoSS uses it.

**Half-rise.** The time for a quantity to get halfway from its starting level to its first peak.

**Half-time.** The time for half of an amount to be made or removed.

**IκBα.** An inhibitor protein. It holds NF-κB in the cytoplasm and carries it back out of the nucleus.

**IKK.** An enzyme complex. Activated by TNF, it marks IκBα for destruction.

**Inhibitor.** A protein that binds to another protein and stops it working.

**Interferon-γ.** An inflammatory signal that makes cells more sensitive to TNF. Used in one published experiment the
model cites.

**Knocked out.** Blocked on purpose: NF-κB cannot protect the cell. In the notebook's controls it is named
`knocked_out`.

**MaBoSS.** The simulator that runs the fate network.

**Marimo.** The notebook program that runs the interactive chapters in your browser.

**Messenger RNA.** A short copy of a gene, made during transcription and read during translation to build a protein.

**Micrometre (µm).** A thousandth of a millimetre. Distances in the model are in micrometres.

**Minutes per unit.** The number of minutes one Calzone unit lasts. The studies sweep this value.

**Necrosis.** Cell death from failure. The cell loses energy, swells and bursts, and its contents spill out. In the
model, NonACD (non-apoptotic cell death).

**Node.** One switch in a Boolean network.

**NF-κB.** A transcription factor: a protein that moves into the nucleus and switches protective genes on. In the model,
the protective route. Its full name is nuclear factor kappa-light-chain-enhancer of activated B cells.

**Nuclear fraction (f).** The share of all NF-κB that is free (not bound to IκBα) and inside the nucleus. Between 0 and 1.

**Nucleus.** The compartment of the cell that holds its DNA and where genes are switched on.

**Occupancy.** The fraction of receptors that are holding a TNF molecule at a given moment. Equal to c/(c + K_d).
Occupancy 1 is the most the model's input allows: the studies use it as a fully held receptor.

**ODE (ordinary differential equation).** A model that gives the rate of change of each amount from the current
amounts. One input gives one smooth curve.

**Oracle.** An answer to a question obtained independently of the code being tested, used to check it.

**Point source.** A single spot that releases a substance, here TNF.

**Protective genes.** Genes that help a cell survive TNF. In the model, NF-κB switches them on.

**Protein.** A long chain of building blocks, folded into a shape. Proteins do most of the work in a cell.

**Puff.** A single burst of TNF, released at one spot at one moment.

**Pulse.** A burst of TNF released at one spot over a short time. The distance study uses pulses of three sizes.

**Race.** The competition, inside the cell, between the protective genes and the death machinery.

**Receptor.** A protein on a cell's surface that catches a signal molecule and passes the signal inside.

**Reactive oxygen.** Chemically aggressive oxygen molecules that damage a cell's parts.

**Relay protein.** A protein that passes a signal along a chain, one after another.

**Rule.** The condition under which a node should be on, written in terms of other nodes.

**Simulation.** A computer run of a model, showing how it behaves over time.

**Species.** In the protein model, one molecule or combination of molecules whose amount is tracked.

**Step.** In the fate network, one arrow in the wiring diagram. "Two steps away" means two arrows. Also used, in the
protein model, for one reaction.

**Stochastic.** Random. A stochastic model gives a probability, not one fixed answer.

**Study 1.** The study that asks whether the composite can protect cells, as experiments show. Its design and results are
in the validation page.

**Survival.** In the fate network, the node for the protective programme: it is on when NF-κB's protective genes are
switched on. In the dose study, "alive" means something different (see Alive). The two are close, but they are not the
same measure.

**TNF (tumour necrosis factor).** A cytokine that starts the race between survival, apoptosis and necrosis in a cell.

**TNFR1.** The receptor that TNF binds in these models: a protein on the cell's surface.

**TNF_R.** The model's TNF input to the receptors, from 0 (none) to 1 (the most the model allows). In the composite it
equals the receptor occupancy.

**Tolerance.** The small difference a check allows between the model and its answer.

**Transcription.** Copying a gene's DNA into a messenger RNA.

**Transcription factor.** A protein that binds to DNA and switches genes on or off. NF-κB is one.

**Translation.** Reading a messenger RNA and building the protein it describes.

**Trimer.** A complex of three identical parts. TNF is a trimer, so one molecule can grip up to three receptors.

**Workbench.** The browser dashboard for studies and runs of the model.

**Wave.** One rise and fall of NF-κB's nuclear fraction. The model's waves are damped: each swing is smaller than the last.
