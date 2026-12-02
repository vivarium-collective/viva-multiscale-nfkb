import marimo

__generated_with = "0.26.0"
app = marimo.App(
    width="medium",
    app_title="For beginners: the model, one chapter at a time",
)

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
    from matplotlib.patches import Rectangle
    from process_bigraph.composite_spec import discover_specs
    from process_bigraph.composite_spec import get as get_composite_spec
    from viva_multiscale_nfkb.core import build_core
    from wigglystuff import (
        GraphWidget,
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

    # The dose study's grid: the held occupancies and death clocks it covers, and the two NF-κB settings.
    OCCUPANCIES = [0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1]
    OCCUPANCY_LABELS = [f"{occupancy:g}" for occupancy in OCCUPANCIES]
    CLOCKS = [30, 60, 120]
    ARM_OF = {"working": "intact", "blocked": "knocked_out"}
    LABEL_OF = {arm: label for label, arm in ARM_OF.items()}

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
def receptor_steps():
    """Arrows from the receptor to the death enzyme caspase-8, and to NF-κB, in the fate network's wiring."""
    _, edges = fate_graph()
    return steps_between(edges, "TNFR", "CASP8"), steps_between(edges, "TNFR", "NFkB")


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


@app.function
def state_readout(state):
    """One sentence on NF-κB at rest, or at the first wave's peak, from the protein model (TNF_R = 1)."""
    if state == "resting":
        share = nfkb_trajectory(0.0)["f"][0]
        return (
            "NF-κB is held outside the nucleus by IκBα, and no protective genes are being switched on. "
            f"About **{100 * share:.2f}%** of NF-κB is free (not bound to IκBα) and inside the nucleus."
        )
    share = nfkb_trajectory(1.0)["f"][24]
    return (
        "IκBα has been destroyed, and NF-κB has flooded into the nucleus. "
        f"Twenty-four minutes after TNF arrives at the model's maximum input, **{100 * share:.0f}%** of NF-κB is inside the nucleus, "
        "the highest point of the first wave."
    )


@app.function
def puff_figure(distance_um, seconds):
    """TNF at one distance from a free puff, over two minutes; a marker shows the chosen time."""
    times = np.linspace(0, 120, 481)
    fig, ax = plt.subplots(figsize=(7, 3))
    ax.plot(times, tnf_from_puff_um(distance_um, times) / KD_UM, color="#2b6cb0")
    ax.axhline(10, color="grey", linestyle="--", linewidth=1)
    ax.axvline(seconds, color="#c05621", linewidth=1)
    ax.set_xlabel("seconds since release")
    ax.set_ylabel("TNF, as a multiple of K_d")
    ax.set_title(f"TNF at {distance_um:.0f} µm from the source")
    return fig


@app.function
def wave_figure(trajectory, minute):
    """NF-κB's nuclear fraction over six hours; a marker shows the chosen minute."""
    fig, ax = plt.subplots(figsize=(7, 3))
    ax.plot(trajectory["t"] / 60.0, trajectory["f"], color="#2b6cb0")
    ax.axvline(minute, color="#c05621", linewidth=1)
    ax.set_xlabel("minutes after TNF arrives")
    ax.set_ylabel("nuclear fraction f")
    ax.set_ylim(0, 1)
    return fig


@app.function
def dose_grid(arm):
    """The dose study's share of cells alive after 24 hours: a row per held occupancy, a column per death clock."""
    points = dose_points()
    return np.array([[pick(points, o, arm, m)["alive_24h"] for m in CLOCKS] for o in OCCUPANCIES])


@app.function
def dose_figure(occupancy_value, minutes, arm):
    """Left: the dose study's percent of cells alive after 24 hours, with the chosen cell outlined. Right: that cell's day."""
    points = dose_points()
    grid = dose_grid(arm)
    row, col = OCCUPANCIES.index(occupancy_value), CLOCKS.index(minutes)
    fig, (grid_ax, curve_ax) = plt.subplots(1, 2, figsize=(10, 3.8), gridspec_kw={"width_ratios": [1, 1.5]})
    grid_ax.imshow(100 * grid, cmap="viridis", vmin=0, vmax=100, aspect="auto")
    for r in range(len(OCCUPANCIES)):
        for c in range(len(CLOCKS)):
            grid_ax.text(c, r, f"{100 * grid[r, c]:.0f}", ha="center", va="center", color="white" if grid[r, c] < 0.5 else "black")
    grid_ax.add_patch(Rectangle((col - 0.5, row - 0.5), 1, 1, fill=False, edgecolor="#c05621", linewidth=3))
    grid_ax.set_xticks(range(len(CLOCKS)), [str(m) for m in CLOCKS])
    grid_ax.set_yticks(range(len(OCCUPANCIES)), OCCUPANCY_LABELS)
    grid_ax.set_xlabel("death clock, minutes per unit")
    grid_ax.set_ylabel("held TNF occupancy")
    grid_ax.set_title(f"NF-κB {LABEL_OF[arm]}: cells alive\nafter 24 hours, %")
    day = pick(points, occupancy_value, arm, minutes)["survival_curve_hourly"]
    curve_ax.plot(range(len(day)), [100 * share for share in day], color="#2b6cb0")
    curve_ax.set_xlabel("hours after TNF is applied")
    curve_ax.set_ylabel("cells alive, %")
    curve_ax.set_ylim(0, 100)
    curve_ax.set_title("The chosen cell of the grid, over the first day")
    fig.tight_layout()
    return fig


@app.function
def check_headline_numbers():
    """Assert every headline number the beginners pages quote. Fixed inputs only: no widget is read here."""
    # Chapter 2: the receptor-to-enzyme distances, from the fate network's rules.
    assert receptor_steps() == (2, 4)

    # Chapter 3: the free-spreading puff at 40 micrometres peaks near 29 times Kd, about 4 seconds after release.
    times = np.arange(0.01, 60.0, 0.01)
    curve = tnf_from_puff_um(40.0, times) / KD_UM
    assert abs(curve.max() - 29.3) < 0.5, curve.max()
    assert abs(times[int(np.argmax(curve))] - 3.9) < 0.2

    # Chapter 4: the protein model, with TNF_R = 1, in one-second steps.
    fine = nfkb_trajectory(1.0, points_per_hour=3600)
    t, f = fine["t"], fine["f"]
    assert abs(f[0] - 0.0077) < 1e-4, f[0]
    peak = first_peak_index(f)
    assert abs(f[peak] - 0.933) < 5e-4, f[peak]
    assert abs(t[peak] / 60.0 - 23.7) < 0.1, t[peak] / 60.0
    assert abs(half_rise_time(t, f) - 337.0) <= 2.0, half_rise_time(t, f)
    assert abs(f[-1] - 0.281) < 1e-3, f[-1]
    second = peak + 1 + first_peak_index(f[peak + 1:])
    assert abs(f[second] - 0.428) < 5e-3, f[second]
    assert abs(t[second] / 60.0 - 135.0) < 2.0, t[second] / 60.0
    hourly = [float(f[int(np.argmin(abs(t - h * 3600.0)))]) for h in (2, 3, 4, 5)]
    for got, want in zip(hourly, (0.351, 0.209, 0.318, 0.265)):
        assert abs(got - want) < 2e-3, (got, want)
    a20_gap = half_rise_time(t, fine["A20"]) - half_rise_time(t, f)
    assert abs(a20_gap - 2107.0) <= 3.0, a20_gap

    # Chapter 5: the fate network at the two ends of the NF-κB input.
    off = fates_at_nfkb_input(0.0)
    on = fates_at_nfkb_input(1.0)
    assert abs(off["Apoptosis"] - 0.910) < 1.5e-3 and abs(off["NonACD"] - 0.090) < 1.5e-3, off
    assert abs(on["Survival"] - 0.014) < 1.5e-3 and abs(on["Apoptosis"] - 0.950) < 1.5e-3, on
    assert abs(on["NonACD"] - 0.032) < 1.5e-3, on

    # Chapter 6: the whole model after ten minutes.
    run = whole_model_after(10)
    assert abs(run["nfkb_fraction"] - 0.70013) < 1e-4, run["nfkb_fraction"]
    assert abs(run["tnf_um"] / KD_UM - 10.0) < 0.01, run["tnf_um"] / KD_UM
    assert abs(run["receptor_occupancy"] - 10.0 / 11.0) < 1e-4
    assert all(run["fates"][k] == 0.0 for k in ("Survival", "Apoptosis", "NonACD"))

    # Chapter 7: the death clock at 30 minutes per unit, from the tutorial's own settings.
    clock = fates_at_clock(30.0)
    assert abs(clock["Survival"] - 0.024) < 1.5e-3 and abs(clock["Apoptosis"] - 0.683) < 1.5e-3, clock
    assert abs(clock["NonACD"] - 0.394) < 1.5e-3, clock

    # Chapter 8: the check file's first lines hold the value the chapter quotes.
    assert "0.5626781" in "\n".join((ROOT / "checks/boolean/pair-nfkb-analytic/case.yaml").read_text().splitlines()[:3])

    # Chapter 9: the dose study's data.
    points = dose_points()
    assert len(points) == 102
    assert abs(pick(points, 0.005, "intact", 30)["alive_24h"] - 0.9376) < 1e-4
    assert abs(pick(points, 1, "knocked_out", 120)["alive_24h"] - 0.1378) < 1e-3

    # Chapter 9: the grid as drawn, read back from the figure, against the numbers 09-what-we-found.md quotes. At the
    # lowest occupancy 93 to 99 in 100 are alive. At occupancy 1, none are alive on the 30-minute clock, and on the
    # 120-minute clock 24 in 100 are alive with NF-κB working and 14 with it blocked.
    for label, alive_at_full_dose_slow_clock in (("working", 24), ("blocked", 14)):
        figure = dose_figure(1, 120, ARM_OF[label])
        grid_axes = figure.axes[0]
        drawn = np.asarray(grid_axes.images[0].get_array())  # percent alive: a row per occupancy, a column per clock
        assert drawn.shape == (len(OCCUPANCIES), len(CLOCKS))
        assert grid_axes.yaxis_inverted(), "row 0 (occupancy 0.005) must be drawn at the top"
        assert [tick.get_text() for tick in grid_axes.get_yticklabels()] == OCCUPANCY_LABELS
        assert [tick.get_text() for tick in grid_axes.get_xticklabels()] == [str(m) for m in CLOCKS]
        assert 93 <= drawn[0].min() and drawn[0].max() <= 99.5, drawn[0]
        assert round(drawn[-1, 0]) == 0, drawn[-1, 0]
        assert round(drawn[-1, 2]) == alive_at_full_dose_slow_clock, (label, drawn[-1, 2])
        assert grid_axes.patches[0].get_xy() == (1.5, len(OCCUPANCIES) - 1.5)  # the outline sits on the chosen cell
        for text in grid_axes.texts:  # every number printed in the grid is the drawn value of its own cell
            column, row = text.get_position()
            assert text.get_text() == f"{drawn[int(row), int(column)]:.0f}"
        plt.close(figure)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # For beginners: the model, one chapter at a time

    This notebook follows the beginners section of the documentation, chapter for chapter. To run it, follow the run
    guide in that section. Most chapters have a control: a blue word or number you drag, click or choose from a list, a slider
    you move, or a play button. Use it, then read the sentence under it.

    A word on the numbers: every number in a chapter comes from a computation run in this notebook, from the
    repository's own data, or from a published value the chapter cites. At the bottom, a button checks the headline
    numbers, so you can see that the notebook still agrees with the documentation.
    """)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 0: meet TNF and NF-κB

    **TNF** is a message that cells send each other. Immune cells release it during inflammation (the body's response to injury or infection), and it reaches a cell
    through TNFR1, a receptor: a protein on the cell's surface that catches a signal and passes it inside.

    **NF-κB** is a protein that switches genes on. A gene is a stretch of DNA that carries the instructions for one protein.
    In a resting cell it is held outside the nucleus (the compartment that holds the DNA), bound to an
    inhibitor called IκBα. After TNF arrives, the inhibitor is destroyed, and NF-κB moves into the nucleus, where it
    switches on protective genes, which help the cell survive TNF.

    Choose a state below. "After TNF" uses the model's maximum TNF input. The readout is the share of NF-κB that is free
    (not bound to IκBα) and inside the nucleus.
    """)


@app.cell
def _():
    state_ui = mo.ui.anywidget(TangleChoice(["resting", "after TNF"]))
    return (state_ui,)


@app.cell(hide_code=True)
def _(state_ui):
    mo.md(f"State: {state_ui}\n\n{state_readout(state_ui.value['choice'])}")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 1: the big picture

    The model has three pieces: the field that carries TNF, the protein model inside the cell, and the fate network, which turns the signals into the share of cells in each fate.
    Here, one slider walks through the first two hours after TNF arrives at a cell, at the model's maximum TNF input.
    Press play, or drag the slider, and watch NF-κB's nuclear fraction, which is the share of NF-κB inside the nucleus.
    """)


@app.cell
def _():
    minute_ui = mo.ui.anywidget(PlaySlider(value=0, min_value=0, max_value=120, step=1, interval_ms=150, width=520))
    return (minute_ui,)


@app.cell(hide_code=True)
def _(minute_ui):
    minute_now = int(minute_ui.value["value"])
    mo.vstack(
        [
            mo.md(f"**Minute {minute_now} after TNF arrives.**"),
            minute_ui,
            mo.md(
                f"NF-κB's nuclear fraction, f, is **{nfkb_trajectory(1.0)['f'][minute_now]:.3f}** "
                "(0 means none in the nucleus; 1 means all of it)."
            ),
        ]
    )


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 2: TNF and cell fate

    Put the steps of the survival chain in order, from the first to the last. The survival chain is the protective side of
    the race: NF-κB's protective genes against the death machinery. Drag a step up or down until the list reads
    in the order the cell follows it.
    """)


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
    chain_in_order = list(chain_ui.value["value"]) == CHAIN_ORDER
    mo.vstack(
        [
            chain_ui,
            mo.md("The order is correct." if chain_in_order else "Not yet. Keep going: the protective proteins come last."),
        ]
    )


@app.cell(hide_code=True)
def _():
    caspase_steps, nfkb_steps = receptor_steps()
    mo.md(
        f"In the fate network, counting arrows from the receptor (a step is one arrow in the wiring): the death enzyme "
        f"caspase-8 is **{caspase_steps}** steps away, and NF-κB is **{nfkb_steps}** steps away. The death signal is "
        "closer to the receptor, so in this model it wins the race more often (chapter 9 shows what that does to survival)."
    )


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 3: how TNF arrives

    A puff of TNF is released at the source. Drag the cell's distance from the source (in micrometres, µm, a thousandth
    of a millimetre), and press play to move the time since release. The curve shows how
    much TNF reaches the cell, in multiples of the dissociation constant, K_d: the TNF level at which half the receptors
    hold TNF. Occupancy is the fraction of receptors holding a TNF molecule. The dashed line is the level the full box, with walls,
    settles to: ten times K_d. This curve has no walls, so it fades after its peak.
    """)


@app.cell
def _():
    distance_ui = mo.ui.anywidget(
        TangleSlider(amount=40, min_value=10, max_value=200, step=1, digits=0, suffix=" µm")
    )
    seconds_ui = mo.ui.anywidget(PlaySlider(value=4, min_value=0, max_value=120, step=1, interval_ms=120, width=520))
    return distance_ui, seconds_ui


@app.cell(hide_code=True)
def _(distance_ui, seconds_ui):
    puff_distance_um = float(distance_ui.value["amount"])
    puff_seconds = float(seconds_ui.value["value"])
    puff_now_um = float(tnf_from_puff_um(puff_distance_um, puff_seconds))
    mo.vstack(
        [
            mo.md(f"The cell is {distance_ui} from the source. **Seconds since release:**"),
            seconds_ui,
            mo.md(
                f"At {puff_distance_um:.0f} µm and {puff_seconds:.0f} s: TNF is **{puff_now_um / KD_UM:.1f}** times the "
                f"dissociation constant, so occupancy is **{occupancy(puff_now_um):.2f}**."
            ),
            puff_figure(puff_distance_um, puff_seconds),
        ]
    )


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 4: NF-κB waves

    Set TNF_R, the model's TNF input to the receptors, from 0 (none) to 1 (the most the model allows). Then press play.
    Each rise and fall is a wave. The model is run for six hours, and the orange marker follows the minute you pick.
    """)


@app.cell
def _():
    tnf_ui = mo.ui.anywidget(
        TangleSlider(amount=1.0, min_value=0.0, max_value=1.0, step=0.05, digits=2, suffix="")
    )
    wave_ui = mo.ui.anywidget(PlaySlider(value=24, min_value=0, max_value=360, step=1, interval_ms=60, width=520))
    return tnf_ui, wave_ui


@app.cell(hide_code=True)
def _(tnf_ui, wave_ui):
    wave_tnf_r = round(float(tnf_ui.value["amount"]), 2)
    wave_traj = nfkb_trajectory(wave_tnf_r)
    wave_minute = int(wave_ui.value["value"])
    mo.vstack(
        [
            mo.md(f"TNF_R is {tnf_ui}. **Minute after TNF arrives:**"),
            wave_ui,
            mo.md(f"At minute {wave_minute}: f = **{wave_traj['f'][wave_minute]:.3f}**, with TNF_R = **{wave_tnf_r:.2f}**."),
            wave_figure(wave_traj, wave_minute),
        ]
    )


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 5: the fate network

    Drag the knob to set NF-κB's nuclear fraction, f (chapter 4), the input the fate network receives: from 0 (none) to 1 (all of
    it). The graph below shows only the network's wiring, and it does not change with the knob. Each dot is a switch, and an arrow from
    one dot to another means the second switch's rule reads the first.

    The three numbers are shares of 20,000 simulated cells with each fate on, after 40 Calzone units. A Calzone unit is the
    network's own unit of time. This table uses Calzone's own published rates, with no clock (chapter 7 links the clock to
    minutes). A cell can carry both the apoptosis and the necrosis switch on, so the shares can overlap. Apoptosis is orderly
    cell death; necrosis, here NonACD, is cell death by bursting.
    """)


@app.cell
def _():
    knob_ui = mo.ui.anywidget(
        Knob(value=0.0, min_value=0.0, max_value=1.0, step=0.05, label="NF-κB input f", size=110)
    )
    return (knob_ui,)


@app.cell(hide_code=True)
def _(knob_ui):
    knob_f = round(float(knob_ui.value["value"]), 2)
    knob_fates = fates_at_nfkb_input(knob_f)
    mo.hstack(
        [
            knob_ui,
            mo.md(
                f"NF-κB input **f = {knob_f:.2f}**. Share of cells with each fate on: survival **{knob_fates['Survival']:.3f}**, "
                f"apoptosis **{knob_fates['Apoptosis']:.3f}**, necrosis (NonACD) **{knob_fates['NonACD']:.3f}**."
            ),
        ],
        justify="start",
        align="center",
        gap=2,
    )


@app.cell(hide_code=True)
def _():
    graph_nodes, graph_edges = fate_graph()
    mo.ui.anywidget(GraphWidget(nodes=graph_nodes, edges=graph_edges, height=460))


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 6: joining the three

    The whole model is run for ten minutes, once. No cell has switched a fate on yet at that point, so the three fate shares
    are zero. The table follows one cell along the chain: the TNF at the cell,
    the receptor occupancy it causes, NF-κB's nuclear fraction, and the share of cells with each fate on. Concentrations
    are in micromolar (µM), a millionth of a mole per litre. Press the button to run it. The first run takes several seconds.
    """)


@app.cell
def _():
    script_mode = mo.app_meta().mode == "script"
    run_model_ui = mo.ui.run_button(label="Run the whole model for ten minutes")
    run_model_ui
    return run_model_ui, script_mode


@app.cell(hide_code=True)
def _(run_model_ui, script_mode):
    mo.stop(not (script_mode or run_model_ui.value))
    whole_run = whole_model_after(10)
    mo.md(
        f"""
        | Link in the chain | Value after 10 minutes |
        |---|---|
        | TNF at the cell | {whole_run['tnf_um']:.6f} µM, which is **{whole_run['tnf_um'] / KD_UM:.1f}** times the dissociation constant |
        | Receptor occupancy (equal to TNF_R here) | **{whole_run['receptor_occupancy']:.3f}** |
        | NF-κB nuclear fraction, f | **{whole_run['nfkb_fraction']:.4f}** |
        | Share with survival on | **{whole_run['fates']['Survival']:.3f}** |
        | Share with apoptosis on | **{whole_run['fates']['Apoptosis']:.3f}** |
        | Share with necrosis (NonACD) on | **{whole_run['fates']['NonACD']:.3f}** |
        """
    )


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 7: the death clock

    The fate network has no seconds of its own, so its unit, the Calzone unit, needs a length. This setting says how many
    minutes one unit lasts. The protective genes keep their speed in real seconds, so the setting changes how fast the death
    machinery runs. The sentence below gives the share of cells with each fate on after eight hours.
    """)


@app.cell
def _():
    clock_widget = TangleSelect(["0.5", "2", "10", "30", "120"])
    clock_widget.choice = "30"  # the constructor starts on the first option
    clock_ui = mo.ui.anywidget(clock_widget)
    return (clock_ui,)


@app.cell(hide_code=True)
def _(clock_ui):
    clock_minutes = float(clock_ui.value["choice"])
    clock_fates = fates_at_clock(clock_minutes)
    mo.md(
        f"One Calzone unit lasts {clock_ui} minutes (choose from the list; the dose study uses 30, 60 and 120). "
        f"After eight hours, share of cells with each fate on: survival **{clock_fates['Survival']:.3f}**, "
        f"apoptosis **{clock_fates['Apoptosis']:.3f}**, necrosis (NonACD) **{clock_fates['NonACD']:.3f}**."
    )


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 8: how we know

    A check is a small test in the repository. It compares the model with an answer found another way. Below is the start
    of one check's file, read from the repository. The excerpt ends with the formula, f = (NFKB_nuc/Kv)/NFKB_total, and
    the value it should give, 0.5626781. The check fails if the model departs from that value.
    """)


@app.cell(hide_code=True)
def _():
    case_head = "\n".join((ROOT / "checks/boolean/pair-nfkb-analytic/case.yaml").read_text().splitlines()[:3])
    mo.md(f"```yaml\n{case_head}\n```\n\nThe full file is `checks/boolean/pair-nfkb-analytic/case.yaml`.")


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 9: what we found

    The dose study held cells in TNF at a set occupancy (the share of receptors holding TNF), and counted how many were
    alive 24 hours later. In the grid, rows are the held occupancy, from 0.005 at the top to 1 (the most the model allows)
    at the bottom, and columns are the death clock in minutes per unit: 30, 60 or 120. Each number is the percentage of
    cells alive after 24 hours. A cell is alive when neither death flag is on. A death flag marks apoptosis or necrosis in a
    cell's final state; this is not the survival switch of chapter 5.

    Use the three controls in the sentence below to choose an occupancy, a death clock, and whether NF-κB is working
    (intact) or blocked (knocked out). The grid switches with NF-κB, the orange outline marks your choice, and the curve
    shows that cell's survival over the first day.
    """)


@app.cell
def _():
    occupancy_ui = mo.ui.anywidget(TangleSelect(OCCUPANCY_LABELS))
    dose_clock_ui = mo.ui.anywidget(TangleSelect([str(m) for m in CLOCKS]))
    arm_ui = mo.ui.anywidget(TangleChoice(list(ARM_OF)))
    return arm_ui, dose_clock_ui, occupancy_ui


@app.cell(hide_code=True)
def _(arm_ui, dose_clock_ui, occupancy_ui):
    dose_occupancy = OCCUPANCIES[OCCUPANCY_LABELS.index(occupancy_ui.value["choice"])]
    dose_minutes = int(dose_clock_ui.value["choice"])
    dose_arm = ARM_OF[arm_ui.value["choice"]]
    dose_alive = pick(dose_points(), dose_occupancy, dose_arm, dose_minutes)["alive_24h"]
    mo.vstack(
        [
            mo.md(
                f"Held occupancy {occupancy_ui}, death clock {dose_clock_ui} minutes per unit, NF-κB {arm_ui}: "
                f"**{100 * dose_alive:.1f}** of every 100 cells are alive after 24 hours."
            ),
            dose_figure(dose_occupancy, dose_minutes, dose_arm),
        ]
    )


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Chapter 10: talking it through

    Put the five sentences of the model's story in order, from the field to the clock. The answer key compares your order
    with the one the chapter uses.
    """)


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
    story_in_order = list(story_ui.value["value"]) == STORY_ORDER
    mo.vstack(
        [
            story_ui,
            mo.md(
                "The story is in the right order." if story_in_order
                else "Not yet. The field comes first, then the receptors, then NF-κB, then the fate network, then the clock."
            ),
        ]
    )


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Check the numbers

    The headline numbers the beginners chapters quote are pinned to values the model must reproduce. The button below
    re-runs those checks against the model as it is now. The first run can take several seconds, and it stops with an
    error if any number has drifted.
    """)


@app.cell
def _():
    check_ui = mo.ui.run_button(label="Check the numbers")
    check_ui
    return (check_ui,)


@app.cell(hide_code=True)
def _(check_ui, script_mode):
    # Script mode runs the checks without the button, so a test can require the sentinel line below.
    mo.stop(not (script_mode or check_ui.value))
    check_headline_numbers()
    print("beginners: every check verified")
    mo.md("Every check passed: the notebook agrees with the documentation.")


if __name__ == "__main__":
    app.run()
