import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium", app_title="For beginners: the model, one chapter at a time")

with app.setup:
    # Everything the chapters use. Names defined here are visible to every cell.
    import importlib.util
    import json
    import re
    import warnings
    from collections import deque
    from pathlib import Path

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    import roadrunner
    from process_bigraph.composite_spec import discover_specs
    from process_bigraph.composite_spec import get as get_composite_spec
    from viva_multiscale_nfkb.core import build_core
    from wigglystuff import (
        GraphWidget,
        HeatmapSelect,
        Knob,
        PlaySlider,
        SortableList,
        TangleChoice,
        TangleSelect,
        TangleSlider,
    )

    # The notebook reads the repository's own files, so it must start from the repository root.
    ROOT = Path.cwd()
    if not (ROOT / "workspace.yaml").is_file():
        raise SystemExit("Run this notebook from the repository root, the folder that holds workspace.yaml.")

    # The composite prints a harmless warning about an optional package it does not need. Hide only that one.
    warnings.filterwarnings("ignore", message="discover_generators")

    CALZONE = ROOT / "workspace/datasets/calzone2010_cellfate/processed"
    LIPNIACKI = ROOT / "workspace/datasets/lipniacki2004/processed"
    DOSE_FILE = ROOT / "workspace/investigations/tnf-fate-in-space/studies/s2-dose/data/dose.json"

    KD_UM = 1.9e-5  # the dissociation constant of TNF at its receptor: 19 picomolar, written in micromolar
    DIFFUSION_UM2_S = 100.0  # how fast TNF spreads, in square micrometres per second
    BOX_UM = 200.0  # the model's box is 200 micrometres wide

    def load_script(relative_path):
        """Load one of the repository's own scripts, without running its __main__ block."""
        spec = importlib.util.spec_from_file_location(Path(relative_path).stem, ROOT / relative_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    # The fate computations and the network parser are the repository's own code. The notebook reuses them.
    boolean_fates_script = load_script("documentation/tutorials/code/boolean_fates.py")
    death_clock_script = load_script("documentation/tutorials/code/death_clock_sweep.py")
    calzone_script = load_script("documentation/science/code/calzone_network.py")

    CHAIN_ORDER = [
        "TNF binds its receptor",
        "The receptor's relay proteins activate IKK, an enzyme complex",
        "IKK marks IκBα for destruction",
        "NF-κB is freed and enters the nucleus",
        "NF-κB switches on protective genes",
        "The protective proteins block the death machinery",
    ]
    STORY_ORDER = [
        "The field spreads TNF from its source, so a cell further away gets less, and later",
        "Receptors catch TNF in proportion to how much is nearby",
        "NF-κB rises and falls inside the cell, in waves that shrink each time",
        "A network of on-off switches turns the signal into shares of cells in three fates",
        "The death clock sets how many minutes one unit of the fate network lasts",
    ]


@app.function
def steps_between(edges, source, target):
    """The fewest arrows from source to target in a list of (from, to) pairs, or None."""
    following = {}
    for start, end in edges:
        following.setdefault(start, []).append(end)
    reached = {source: 0}
    queue = deque([source])
    while queue:
        here = queue.popleft()
        for there in following.get(here, []):
            if there not in reached:
                reached[there] = reached[here] + 1
                queue.append(there)
    return reached.get(target)

@app.function
def fate_graph():
    """The fate network's nodes, and an arrow from each node to every node its rule reads."""
    network = (CALZONE / "cellfate_coupled.bnd").read_text()
    nodes = calzone_script._nodes(network)
    keywords = {"AND", "OR", "NOT"}
    edges = sorted(
        {
            (token, name)
            for name, fields in nodes.items()
            for token in re.findall(r"[A-Za-z_]\w*", fields.get("logic", ""))
            if token not in keywords and token in nodes
        }
    )
    return sorted(nodes), edges

@app.function
@mo.cache
def fates_at_nfkb_input(nfkb_on):
    """Fate probabilities at TNF on, with NF-κB's input held at nfkb_on (tutorial 2's computation)."""
    return boolean_fates_script.fates(nfkb_on)

@app.function
@mo.cache
def fates_at_clock(minutes_per_unit):
    """Fate probabilities after 8 hours, with the death clock set to minutes_per_unit (tutorial 4's computation)."""
    return death_clock_script.fates(1.0 / (60.0 * minutes_per_unit))

@app.function
@mo.cache
def nfkb_trajectory(tnf_r, points_per_hour=60):
    """NF-κB's nuclear fraction f, and A20 protein, for six hours after TNF_R is set to tnf_r (libRoadRunner)."""
    steady = json.loads((LIPNIACKI / "lipniacki2004_steady_state.json").read_text())
    model = roadrunner.RoadRunner(str(LIPNIACKI / "lipniacki2004_driven.xml"))
    for species, amount in steady["species"].items():
        model.model[f"init([{species}])"] = amount
    model["TNF_R"] = tnf_r
    hours = 6
    result = model.simulate(0, hours * 3600.0, hours * points_per_hour + 1)
    names = list(result.colnames)
    data = np.asarray(result, dtype=float)

    def column(name):
        return data[:, names.index(f"[{name}]")]

    kv = float(model["Kv"])
    nuclear = column("NFKB_nuc")
    total = column("IKKactive_IkB_NFKB") + column("NFKB") + column("IkB_NFKB") + (nuclear + column("IkB_NFKB_nuc")) / kv
    return {"t": data[:, 0], "f": (nuclear / kv) / total, "A20": column("A20")}

@app.function
def first_peak_index(values):
    """Index of the first local maximum of a curve."""
    rises = np.diff(values)
    return int(np.where((rises[:-1] > 0) & (rises[1:] <= 0))[0][0]) + 1

@app.function
def half_rise_time(t, values):
    """Time at which a curve first reaches halfway from its start to its first peak."""
    peak = first_peak_index(values)
    halfway = values[0] + (values[peak] - values[0]) / 2
    return t[int(np.argmax(values >= halfway))]

@app.function
@mo.cache
def whole_model_after(minutes):
    """Run the full composite (field, protein model, fate network) for a number of minutes."""
    discover_specs(workspace=ROOT / "viva_multiscale_nfkb")
    spec = get_composite_spec("tnf_field_cell.tnf-field-cell")
    composite = spec.to_composite({}, core=build_core())
    composite.run(minutes * 60.0)
    state = composite.state
    return {
        "tnf_um": float(state["tnf_at_cell"]["TNF"]),
        "receptor_occupancy": float(state["tnf_occupancy"]["TNF_R"]),
        "nfkb_fraction": float(state["nfkb_fraction"]),
        "fates": {
            name: float(state["node_probabilities"][name])
            for name in ("Survival", "Apoptosis", "NonACD")
        },
    }

@app.function
def tnf_from_puff_um(distance_um, seconds):
    """TNF concentration (µM) at a distance from a puff released at time zero, spreading freely in two dimensions.

    The puff is sized so that, once it has spread evenly over the box, the level is ten times the dissociation constant.
    """
    amount = 10.0 * KD_UM * BOX_UM * BOX_UM
    sigma_squared = 5.0**2 + 2.0 * DIFFUSION_UM2_S * np.asarray(seconds, dtype=float)
    return amount / (2.0 * np.pi * sigma_squared) * np.exp(-(distance_um**2) / (2.0 * sigma_squared))

@app.function
def occupancy(tnf_um):
    """Fraction of receptors holding TNF, for a TNF concentration in micromolar."""
    return tnf_um / (tnf_um + KD_UM)

@app.function
def dose_points():
    return json.loads(DOSE_FILE.read_text())["points"]

@app.function
def pick(point_list, occupancy_value, arm, minutes):
    """The dose study's point for one held occupancy, NF-κB arm and death clock."""
    return next(
        point
        for point in point_list
        if point["exposure"] == f"occ{occupancy_value}" and point["arm"] == arm and point["minutes_per_unit"] == minutes
    )


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # For beginners: the model, one chapter at a time

    This notebook follows the beginners section of the documentation, chapter for chapter. Most chapters have a
    control. Move a slider or press play, and read the sentence under it. Install the project and its notebook tools first (see the run guide). After that, nothing else is needed beyond
    the project itself.

    A word on the numbers: every number in a chapter comes from a computation run in this notebook, or from the
    repository's own data, or from a published value the chapter cites. The last cell checks the headline numbers, so you can see that the notebook still agrees
    with the documentation.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 0: meet TNF and NF-κB

    **TNF** is a message that cells send each other. Immune cells release it during inflammation (the body's response to injury or infection), and it reaches a cell
    through TNFR1, a receptor: a protein on the cell's surface that catches a signal and passes it inside.

    **NF-κB** is a protein that switches genes on. A gene is a stretch of DNA that carries the instructions for one protein.
    In a resting cell it is held outside the nucleus (the compartment that holds the DNA), bound to an
    inhibitor called IκBα. After TNF arrives, the inhibitor is destroyed, and NF-κB moves into the nucleus, where it
    switches on protective genes, which help the cell survive TNF. Choose a state below. "After TNF" uses the model's maximum TNF input. The
    share of NF-κB that is free (not bound to IκBα) and inside the nucleus in each.
    """)
    return


@app.cell
def _():
    state_ui = mo.ui.anywidget(TangleChoice(["resting", "after TNF"]))
    return (state_ui,)


@app.cell(hide_code=True)
def _(state_ui):
    if state_ui.value["choice"] == "resting":
        _f = nfkb_trajectory(0.0)["f"][0]
        _words = (
            "NF-κB is held outside the nucleus by IκBα, and no protective genes are being switched on. "
            f"About **{100 * _f:.2f}%** of NF-κB is free (not bound to IκBα) and inside the nucleus."
        )
    else:
        _f = nfkb_trajectory(1.0)["f"][24]
        _words = (
            "IκBα has been destroyed, and NF-κB has flooded into the nucleus. "
            f"Twenty-four minutes after TNF arrives at the model's maximum input, **{100 * _f:.0f}%** of NF-κB is inside the nucleus, "
            "the highest point of the first wave."
        )
    mo.vstack([state_ui, mo.md(_words)])
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 1: the big picture

    The model has three pieces: the field that carries TNF, the protein model inside the cell, and the fate network, which turns the signals into the share of cells in each fate.
    Here, one slider walks through the first two hours after TNF arrives at a cell, at the model's maximum TNF input.
    Press play, or drag the slider, and watch NF-κB's nuclear fraction, which is the share of NF-κB inside the nucleus.
    """)
    return


@app.cell
def _():
    minute_ui = mo.ui.anywidget(PlaySlider(value=0, min_value=0, max_value=120, step=1, interval_ms=150, width=520))
    return (minute_ui,)


@app.cell(hide_code=True)
def _(minute_ui):
    _traj = nfkb_trajectory(1.0)
    _minute = int(minute_ui.value["value"])
    mo.vstack(
        [
            mo.md(f"**Minute {_minute} after TNF arrives.**"),
            minute_ui,
            mo.md(f"NF-κB's nuclear fraction, f, is **{_traj['f'][_minute]:.3f}** (0 means none in the nucleus; 1 means all of it)."),
        ]
    )
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 2: TNF and cell fate

    Put the steps of the survival chain in order, from the first to the last. The survival chain is the protective side of
    the race: NF-κB's protective genes against the death machinery. Drag a step up or down until the list reads
    in the order the cell follows it.
    """)
    return


@app.cell
def _():
    chain_ui = mo.ui.anywidget(
        SortableList(
            [CHAIN_ORDER[i] for i in (3, 0, 5, 1, 4, 2)],
            label="The survival chain, first step at the top",
        )
    )
    return (chain_ui,)


@app.cell(hide_code=True)
def _(chain_ui):
    _in_order = list(chain_ui.value["value"]) == CHAIN_ORDER
    mo.vstack(
        [
            chain_ui,
            mo.md("The order is correct." if _in_order else "Not yet. Keep going: the protective proteins come last."),
        ]
    )
    return


@app.cell(hide_code=True)
def _():
    _nodes, _edges = fate_graph()
    _caspase_steps = steps_between(_edges, "TNFR", "CASP8")
    _nfkb_steps = steps_between(_edges, "TNFR", "NFkB")
    mo.md(
        f"In the fate network, counting arrows from the receptor (a step is one arrow in the wiring): the death enzyme "
        f"caspase-8 is **{_caspase_steps}** steps away, and NF-κB is **{_nfkb_steps}** steps away. The death signal is "
        "closer to the receptor, so in this model it wins the race more often (chapter 9 shows what that does to survival)."
    )
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 3: how TNF arrives

    Move the cell's distance from a puff of TNF released at the source (in micrometres, µm, a thousandth of a millimetre), and the time since release. The curve shows how
    much TNF reaches the cell, in multiples of the dissociation constant, K_d: the TNF level at which half the receptors
    hold TNF. Occupancy is the fraction of receptors holding a TNF molecule. The dashed line is the level the full box, with walls,
    settles to: ten times K_d. This curve has no walls, so it fades after its peak.
    """)
    return


@app.cell
def _():
    distance_ui = mo.ui.anywidget(
        TangleSlider(amount=40, min_value=10, max_value=200, step=1, digits=0, suffix=" µm")
    )
    seconds_ui = mo.ui.anywidget(PlaySlider(value=4, min_value=0, max_value=120, step=1, interval_ms=120, width=520))
    return distance_ui, seconds_ui


@app.cell(hide_code=True)
def _(distance_ui, seconds_ui):
    _d = float(distance_ui.value["amount"])
    _s = float(seconds_ui.value["value"])
    _now = float(tnf_from_puff_um(_d, _s))
    _times = np.linspace(0, 120, 481)
    _curve = tnf_from_puff_um(_d, _times) / KD_UM
    _fig, _ax = plt.subplots(figsize=(7, 3))
    _ax.plot(_times, _curve, color="#2b6cb0")
    _ax.axhline(10, color="grey", linestyle="--", linewidth=1)
    _ax.axvline(_s, color="#c05621", linewidth=1)
    _ax.set_xlabel("seconds since release")
    _ax.set_ylabel("TNF, as a multiple of K_d")
    _ax.set_title(f"TNF at {_d:.0f} µm from the source")
    mo.vstack(
        [
            mo.md("**Distance from the source**"),
            distance_ui,
            mo.md("**Seconds since release**"),
            seconds_ui,
            mo.md(
                f"At {_d:.0f} µm and {_s:.0f} s: TNF is **{_now / KD_UM:.1f}** times the dissociation constant, so "
                f"occupancy is **{occupancy(_now):.2f}**."
            ),
            _fig,
        ]
    )
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 4: NF-κB waves

    Set TNF_R, the model's TNF input to the receptors, from 0 (none) to 1 (the most the model allows). Then press play.
    Each rise and fall is a wave. The model is run for six hours, and the orange marker follows the minute you pick.
    """)
    return


@app.cell
def _():
    tnf_ui = mo.ui.anywidget(
        TangleSlider(amount=1.0, min_value=0.0, max_value=1.0, step=0.05, digits=2, suffix="")
    )
    wave_ui = mo.ui.anywidget(PlaySlider(value=24, min_value=0, max_value=360, step=1, interval_ms=60, width=520))
    return tnf_ui, wave_ui


@app.cell(hide_code=True)
def _(tnf_ui, wave_ui):
    _traj = nfkb_trajectory(round(float(tnf_ui.value["amount"]), 2))
    _minutes = _traj["t"] / 60.0
    _minute = int(wave_ui.value["value"])
    _fig, _ax = plt.subplots(figsize=(7, 3))
    _ax.plot(_minutes, _traj["f"], color="#2b6cb0")
    _ax.axvline(_minute, color="#c05621", linewidth=1)
    _ax.set_xlabel("minutes after TNF arrives")
    _ax.set_ylabel("nuclear fraction f")
    _ax.set_ylim(0, 1)
    mo.vstack(
        [
            mo.md("**TNF_R, the TNF input (0 = none, 1 = the most the model allows)**"),
            tnf_ui,
            mo.md("**Minute after TNF arrives**"),
            wave_ui,
            mo.md(f"At minute {_minute}: f = **{_traj['f'][_minute]:.3f}**, with TNF_R = **{float(tnf_ui.value['amount']):.2f}**."),
            _fig,
        ]
    )
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 5: the fate network

    Drag the knob to set NF-κB's nuclear fraction, f (chapter 4), the input the fate network receives: from 0 (none) to 1 (all of
    it). The graph shows only the network's wiring, and it does not change with the knob. Each dot is a switch, and an arrow from
    one dot to another means the second switch's rule reads the first. The three numbers are shares of 20,000 simulated
    cells with each fate on, after 40 Calzone units. A Calzone unit is the network's own unit of time. This table uses Calzone's
    own published rates, with no clock (chapter 7 links the clock to minutes). A cell can carry both
    the apoptosis and the necrosis switch on, so the shares can overlap. Apoptosis is orderly cell death; necrosis, here
    NonACD, is cell death by bursting.
    """)
    return


@app.cell
def _():
    knob_ui = mo.ui.anywidget(
        Knob(value=0.0, min_value=0.0, max_value=1.0, step=0.05, label="NF-κB input f", size=110)
    )
    return (knob_ui,)


@app.cell(hide_code=True)
def _(knob_ui):
    _f = round(float(knob_ui.value["value"]), 2)
    _fates = fates_at_nfkb_input(_f)
    mo.vstack(
        [
            knob_ui,
            mo.md(
                f"NF-κB input **f = {_f:.2f}**. Share of cells with each fate on: survival **{_fates['Survival']:.3f}**, "
                f"apoptosis **{_fates['Apoptosis']:.3f}**, necrosis (NonACD) **{_fates['NonACD']:.3f}**."
            ),
        ]
    )
    return


@app.cell(hide_code=True)
def _():
    _nodes, _edges = fate_graph()
    mo.ui.anywidget(GraphWidget(nodes=_nodes, edges=_edges, height=460))
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 6: joining the three

    The whole model is run for ten minutes, once. No cell has switched a fate on yet at that point, so the three fate shares
    are zero. The table follows one cell along the chain: the TNF at the cell,
    the receptor occupancy it causes, NF-κB's nuclear fraction, and the share of cells with each fate on. Concentrations
    are in micromolar (µM), a millionth of a mole per litre.
    """)
    return


@app.cell(hide_code=True)
def _():
    _run = whole_model_after(10)
    _kd_times = _run["tnf_um"] / KD_UM
    mo.md(
        f"""
        | Link in the chain | Value after 10 minutes |
        |---|---|
        | TNF at the cell | {_run['tnf_um']:.6f} µM, which is **{_kd_times:.1f}** times the dissociation constant |
        | Receptor occupancy (equal to TNF_R here) | **{_run['receptor_occupancy']:.3f}** |
        | NF-κB nuclear fraction, f | **{_run['nfkb_fraction']:.4f}** |
        | Share with survival on | **{_run['fates']['Survival']:.3f}** |
        | Share with apoptosis on | **{_run['fates']['Apoptosis']:.3f}** |
        | Share with necrosis (NonACD) on | **{_run['fates']['NonACD']:.3f}** |
        """
    )
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 7: the death clock

    The fate network has no seconds of its own, so its unit, the Calzone unit, needs a length. This setting says how many
    minutes one unit lasts. The protective genes keep their speed in real seconds, so the setting changes how fast the death
    machinery runs. The sentence below gives the share of cells with each fate on after eight hours.
    """)
    return


@app.cell
def _():
    _clock_widget = TangleSelect(["0.5", "2", "10", "30", "120"])
    _clock_widget.choice = "30"
    clock_ui = mo.ui.anywidget(_clock_widget)
    return (clock_ui,)


@app.cell(hide_code=True)
def _(clock_ui):
    _minutes = float(clock_ui.value["choice"])
    _fates = fates_at_clock(_minutes)
    mo.vstack(
        [
            mo.md(f"One Calzone unit lasts **{_minutes:g} minutes**. Choose a value from the list (the dose study uses 30, 60 and 120):"),
            clock_ui,
            mo.md(
                f"After eight hours, share of cells with each fate on: survival **{_fates['Survival']:.3f}**, apoptosis **{_fates['Apoptosis']:.3f}**, "
                f"necrosis (NonACD) **{_fates['NonACD']:.3f}**."
            ),
        ]
    )
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 8: how we know

    A check is a small test in the repository. It compares the model with an answer found another way. Here is the start of
    one check's file, read from the
    repository. In the first lines below, the part after 'f =' is the formula, and 0.5626781 is the value it should produce. The check
    fails if the model departs
    from that value.
    """)
    return


@app.cell(hide_code=True)
def _():
    _case = (ROOT / "checks/boolean/pair-nfkb-analytic/case.yaml").read_text()
    _head = "\n".join(_case.splitlines()[:3])
    mo.md(f"```yaml\n{_head}\n```\n\nThe full file is `checks/boolean/pair-nfkb-analytic/case.yaml`.")
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 9: what we found

    The dose study held cells in TNF at a set occupancy (the share of receptors holding TNF), and counted how many were
    alive 24 hours later. Rows are the
    held occupancy, in order from 0.005 to 1 (the most the model allows). Columns are the death clock in minutes per unit: 30,
    60 or 120. Each number is the share of cells alive after 24 hours, with NF-κB working. A cell is alive when neither
    death flag is on. A death flag marks apoptosis or necrosis in a cell's final state; this is not the survival switch of
    chapter 5. The top-left cell is selected at first. Pick a cell to see its survival over the first day, and
    switch NF-κB between working (intact) and blocked (knocked out).
    """)
    return


@app.cell
def _():
    _points = dose_points()
    occupancies = [0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1]
    clocks = [30, 60, 120]
    grid = np.array(
        [[pick(_points, o, "intact", m)["alive_24h"] for m in clocks] for o in occupancies]
    )
    heat_ui = mo.ui.anywidget(
        HeatmapSelect(
            grid,
            x_range=(0, 3),
            y_range=(0, 8),
            x_label="death clock: columns are 30, 60 and 120 minutes per unit",
            y_label="held TNF occupancy: rows from 0.005 to 1",
            cell_width=60,
            cell_height=34,
        )
    )
    arm_ui = mo.ui.anywidget(TangleChoice(["intact", "knocked_out"]))
    return arm_ui, clocks, grid, heat_ui, occupancies


@app.cell(hide_code=True)
def _(arm_ui, clocks, heat_ui, occupancies):
    _row = heat_ui.value["pinned_row"]
    _col = heat_ui.value["pinned_col"]
    _row = 0 if _row is None else int(_row)
    _col = 0 if _col is None else int(_col)
    _occ = occupancies[_row]
    _min = clocks[_col]
    _arm = arm_ui.value["choice"]
    _point = pick(dose_points(), _occ, _arm, _min)
    _fig, _ax = plt.subplots(figsize=(7, 3))
    _ax.plot(range(len(_point["survival_curve_hourly"])), [100 * v for v in _point["survival_curve_hourly"]], color="#2b6cb0")
    _ax.set_xlabel("hours after TNF is applied")
    _ax.set_ylabel("cells alive, %")
    _ax.set_ylim(0, 100)
    mo.vstack(
        [
            heat_ui,
            arm_ui,
            mo.md(
                f"Occupancy **{_occ}**, death clock **{_min} minutes per unit**, NF-κB **{'working' if _arm == 'intact' else 'blocked'}**: "
                f"**{100 * _point['alive_24h']:.1f}** of every 100 cells are alive after 24 hours."
            ),
            _fig,
        ]
    )
    return


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 10: talking it through

    Put the five sentences of the model's story in order, from the field to the clock. The answer key compares your order
    with the one the chapter uses.
    """)
    return


@app.cell
def _():
    story_ui = mo.ui.anywidget(
        SortableList(
            [STORY_ORDER[i] for i in (2, 4, 0, 3, 1)],
            label="The model's story, first sentence at the top",
        )
    )
    return (story_ui,)


@app.cell(hide_code=True)
def _(story_ui):
    _in_order = list(story_ui.value["value"]) == STORY_ORDER
    mo.vstack(
        [
            story_ui,
            mo.md(
                "The story is in the right order." if _in_order
                else "Not yet. The field comes first, then the receptors, then NF-κB, then the fate network, then the clock."
            ),
        ]
    )
    return


@app.cell
def _():
    # Pinned checks. Fixed inputs only: no widget is read here, so a reader's first drag cannot change them.
    # Each number is one the beginners pages quote.

    # Chapter 2: the receptor-to-enzyme distances, from the fate network's rules.
    _nodes, _edges = fate_graph()
    assert steps_between(_edges, "TNFR", "CASP8") == 2
    assert steps_between(_edges, "TNFR", "NFkB") == 4

    # Chapter 3: the free-spreading puff at 40 micrometres peaks near 29 times Kd, about 4 seconds after release.
    _times = np.arange(0.01, 60.0, 0.01)
    _curve = tnf_from_puff_um(40.0, _times) / KD_UM
    assert abs(_curve.max() - 29.3) < 0.5, _curve.max()
    assert abs(_times[int(np.argmax(_curve))] - 3.9) < 0.2

    # Chapter 4: the protein model, with TNF_R = 1, in one-second steps.
    _fine = nfkb_trajectory(1.0, points_per_hour=3600)
    _t, _f = _fine["t"], _fine["f"]
    assert abs(_f[0] - 0.0077) < 1e-4, _f[0]
    _peak = first_peak_index(_f)
    assert abs(_f[_peak] - 0.933) < 5e-4, _f[_peak]
    assert abs(_t[_peak] / 60.0 - 23.7) < 0.1, _t[_peak] / 60.0
    assert abs(half_rise_time(_t, _f) - 337.0) <= 2.0, half_rise_time(_t, _f)
    assert abs(_f[-1] - 0.281) < 1e-3, _f[-1]
    _second = _peak + 1 + first_peak_index(_f[_peak + 1:])
    assert abs(_f[_second] - 0.428) < 5e-3, _f[_second]
    assert abs(_t[_second] / 60.0 - 135.0) < 2.0, _t[_second] / 60.0
    _hourly = [float(_f[int(np.argmin(abs(_t - h * 3600.0)))]) for h in (2, 3, 4, 5)]
    for _got, _want in zip(_hourly, (0.351, 0.209, 0.318, 0.265)):
        assert abs(_got - _want) < 2e-3, (_got, _want)
    _a20_half = half_rise_time(_t, _fine["A20"])
    _f_half = half_rise_time(_t, _f)
    assert abs((_a20_half - _f_half) - 2107.0) <= 3.0, _a20_half - _f_half

    # Chapter 5: the fate network at the two ends of the NF-κB input.
    _off = fates_at_nfkb_input(0.0)
    _on = fates_at_nfkb_input(1.0)
    assert abs(_off["Apoptosis"] - 0.910) < 1.5e-3 and abs(_off["NonACD"] - 0.090) < 1.5e-3, _off
    assert abs(_on["Survival"] - 0.014) < 1.5e-3 and abs(_on["Apoptosis"] - 0.950) < 1.5e-3, _on
    assert abs(_on["NonACD"] - 0.032) < 1.5e-3, _on

    # Chapter 6: the whole model after ten minutes.
    _run = whole_model_after(10)
    assert abs(_run["nfkb_fraction"] - 0.70013) < 1e-4, _run["nfkb_fraction"]
    assert abs(_run["tnf_um"] / KD_UM - 10.0) < 0.01, _run["tnf_um"] / KD_UM
    assert abs(_run["receptor_occupancy"] - 10.0 / 11.0) < 1e-4
    assert all(_run["fates"][k] == 0.0 for k in ("Survival", "Apoptosis", "NonACD"))

    # Chapter 7: the death clock at 30 minutes per unit, from the tutorial's own settings.
    _clock = fates_at_clock(30.0)
    assert abs(_clock["Survival"] - 0.024) < 1.5e-3 and abs(_clock["Apoptosis"] - 0.683) < 1.5e-3, _clock
    assert abs(_clock["NonACD"] - 0.394) < 1.5e-3, _clock

    # Chapter 9: the dose study's data.
    _points = dose_points()
    assert len(_points) == 102
    assert abs(pick(_points, 0.005, "intact", 30)["alive_24h"] - 0.9376) < 1e-4
    assert abs(pick(_points, 1, "knocked_out", 120)["alive_24h"] - 0.1378) < 1e-3

    print("beginners: every check verified")
    return


if __name__ == "__main__":
    app.run()
