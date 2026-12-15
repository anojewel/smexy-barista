"""👾 Dial in a new bean: a calculator for the grind that gives the shot you want, from one test shot.

Run from the repo root:
    .venv/bin/streamlit run app.py
"""
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

from src.models import PortaFilter, Bean, GrindSetting, Experiment, Recipe

# multiply to convert into SI, divide to convert back
mm = 1e-3
g = 1e-3
ml = 1e-6

# one coffee colour for every chart
COFFEE = "#8b5a2b"

# 👾 the solver needs a basket and a puck height, but both cancel from d / d_ref
# (A cancels in Darcy's ratio, and H / H_ref = m / m_ref at the same tamp), so fixed stand-ins do
BASKET = PortaFilter(58 * mm)
TAMP_PER_GRAM = 15 * mm / 18      # about 15 mm for 18 g in a 58 mm basket

st.set_page_config(page_title="Dial in a new bean", page_icon="☕️", layout="wide")
# anchor=False drops the "Link to heading" tab stop (same on every header below)
st.title("Dial in a new bean", icon="☕️", anchor=False)
st.markdown(
    "New coffee? Pull **one test shot** at any grind, weigh it and time it. "
    "This tells you whether to grind **finer or coarser** to get the shot you want."
)

# ---------------------------------------------------------------- inputs on the left, the answer on the right
left, right = st.columns(2, gap="large")
with left:
    # 👾 compact: subheaders, and the number inputs three to a row
    st.subheader("1. Your test shot", anchor=False)
    c1, c2, c3 = st.columns(3)
    ref_dose = c1.number_input("Coffee in (g)", 5.0, 30.0, 18.0, 0.1, format="%.1f",
                               help="The ground coffee you put in.")
    ref_out = c2.number_input("Espresso out (g)", 5.0, 100.0, 40.0, 0.5, format="%.1f",
                              help="Weigh the cup. 1 g of espresso is about 1 ml.")
    ref_time = c3.number_input("Time (s)", 5.0, 90.0, 24.0, 1.0, format="%.0f",
                               help="How long the shot ran.")
    dial = st.text_input("Grinder setting you used (optional)", placeholder="e.g. 15",
                         help="Enter the number on your grinder to get a suggested new setting.")
    st.caption("It doesn't have to taste good: it only shows how this coffee flows at this grind.")

    st.subheader("2. The shot you want", anchor=False)
    c1, c2, c3 = st.columns(3)
    ratio = c1.number_input("Out per gram of coffee", 0.5, 5.0, 2.0, 0.1, format="%.1f",
                            help="2 means twice as much espresso as coffee, a common place to start. "
                                 "Higher is lighter, lower is stronger.")
    time = c2.number_input("Time (s)", 5.0, 90.0, 30.0, 1.0, format="%.0f", key="target_time",
                           help="25 to 30 s is a common place to start.")
    # 👾 the dose, moved up from the removed More settings: the one side feature kept
    dose = c3.number_input("Coffee in (g)", 5.0, 30.0, ref_dose, 0.1, format="%.1f", key="target_dose",
                           help="Starts at your test shot's dose. Change it to use more or less coffee.")

# ---------------------------------------------------------------- model
# 👾 same pressure for both shots, so it cancels too; no names, no grain count
reference = Experiment(ref_dose * g, BASKET, Bean(""), GrindSetting("", dial),
                       tamp_height=TAMP_PER_GRAM * ref_dose, output=ref_out * g, flow_time=ref_time)
recipe = Recipe(dose=dose * g, ratio=ratio, time=time)
dose_changed = abs(dose / ref_dose - 1) > 0.005


def closed_form(r):
    """d / d_ref from the notebook, for a ratio r and this page's doses and times."""
    return (dose / ref_dose) * np.sqrt((r / reference.ratio) * (ref_time / time))


# ---------------------------------------------------------------- the answer, in the right column
with right:
    st.subheader("Your answer", anchor=False)
    prediction = recipe.predict(reference)

    change = prediction.grind_ratio - 1
    now = f"setting {dial.strip()}" if dial.strip() else "your test shot"
    target = f"aim for **{recipe.output / g:.0f} g** of espresso in **{time:g} s**."
    # suggested setting: assume the dial number is proportional to grain size, s / s_ref = d / d_ref
    try:
        dial_number = float(dial.strip().replace(",", "."))
    except ValueError:
        dial_number = None
    new_setting = (dial_number * prediction.grind_ratio
                   if dial_number is not None and dial_number > 0 else None)
    if abs(change) < 0.005:
        direction = None
        st.success(f"### Keep your grind\n{'At ' + now + ': ' + target if dial.strip() else target.capitalize()}")
    else:
        direction = "coarser" if change > 0 else "finer"
        headline = f"Grind {direction}" + (f": try setting {new_setting:.1f}" if new_setting is not None else "")
        st.success(f"### {headline}\nAbout {abs(change) * 100:.0f}% {direction} than {now}. Then {target}")
        if new_setting is not None:
            st.markdown(f"**Assumes** the number on your grinder grows in step with grain size: twice the number, "
                        f"twice the size, so {abs(change) * 100:.0f}% {direction} takes "
                        f"{dial_number:g} to {new_setting:.1f}. Many grinders don't work like that, so treat it as "
                        f"a first try.")

    # why: one line for each thing that moves the grind (d² ∝ Q H)
    reasons = []
    flow_change = recipe.flow_rate / reference.flow_rate - 1
    if abs(flow_change) > 0.005:
        reasons.append(
            "Your test shot ran **faster** (more espresso each second) than the shot you want. "
            "A finer grind leaves smaller gaps between the grains, so the water flows through more slowly."
            if flow_change < 0 else
            "Your test shot ran **slower** (less espresso each second) than the shot you want. "
            "A coarser grind leaves bigger gaps between the grains, so the water flows through faster.")
    if dose_changed:
        reasons.append(
            "You're using more coffee, so the puck is taller and holds the water back: that needs a coarser grind."
            if dose > ref_dose else
            "You're using less coffee, so the puck is shorter and lets the water through: that needs a finer grind.")
    if reasons:
        st.markdown("**Why:**\n" + "\n".join(f"- {reason}" for reason in reasons))

    if direction:
        first = (f"Set your grinder to about {new_setting:.1f} and pull a shot."
                 if new_setting is not None else
                 f"Turn toward {direction} in small steps and pull a shot.")
        st.markdown(f"**How to dial it in:** {first} If it's still off, enter that shot as your test shot "
                    f"and go again: each round starts closer, so it lands closer.")

solver_time = prediction.bed.solve(recipe.pressure).time_to(recipe.output)

# the grind across ratios: a dense formula line and solver points on top
ratio_line = np.linspace(min(1.0, 0.8 * ratio), max(3.0, 1.2 * ratio), 101)
ratio_points = np.linspace(ratio_line[0], ratio_line[-1], 11)
solver_points = np.array([Recipe(dose * g, r, time).predict(reference).grind_ratio for r in ratio_points])

# ---------------------------------------------------------------- charts
tab_curve, tab_details = st.tabs(["Grind for other ratios", "Behind the numbers"])

with tab_curve:
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(ratio_line, closed_form(ratio_line), "-", color=COFFEE, lw=2, label=f"prediction, {time:g} s shot")
    ax.plot([ratio], [prediction.grind_ratio], "*", color="tab:red", ms=15, label="the shot you want", zorder=3)
    ax.axhline(1, color="grey", lw=0.8, ls=":", label="your test grind")
    ax.set_xlabel("espresso out per gram of coffee")
    ax.set_ylabel("grind size, relative to your test shot\n(above 1 is coarser)")
    ax.legend()
    curve_words = (f"How coarse to grind for each ratio, for a {time:g} s shot with {dose:g} g of coffee. "
                   f"A higher ratio needs a coarser grind, since more espresso has to come through in the same time. "
                   f"At {ratio:g} the grind is {prediction.grind_ratio:.2f} times your test grind.")
    # alt text; 800 px wide, so the chart text comes out near the page's text size
    st.pyplot(fig, alt=curve_words, width=800)
    plt.close(fig)
    st.markdown(curve_words)
    with st.expander("Show as a table"):
        st.dataframe({"Espresso out per gram": np.round(ratio_points, 2),
                      "Grind relative to your test shot": np.round(solver_points, 3)}, hide_index=True)

with tab_details:
    # 👾 table and chart side by side, the two text checks below them
    table_col, chart_col = st.columns(2, gap="large")
    # 👾 only rows that don't depend on the stand-in basket and puck height
    table_col.markdown(
        rf"""
| | Test shot | Shot you want |
|---|---|---|
| Coffee in | {ref_dose:g} g | {dose:g} g |
| Espresso out | {ref_out:g} g (1:{reference.ratio:.2f}) | {recipe.output / g:.1f} g (1:{ratio:g}) |
| Time | {ref_time:g} s | {time:g} s |
| Flow rate $Q$ | {reference.flow_rate / ml:.3f} ml/s | {recipe.flow_rate / ml:.3f} ml/s |
| Grind ratio $d/d_\text{{ref}}$ | 1 | {prediction.grind_ratio:.3f} |
"""
    )
    # 👾 600 px wide and about 230 px tall, the height of the six-row table beside it
    fig, ax = plt.subplots(figsize=(6, 2.0))
    ax.plot(ratio_line, closed_form(ratio_line), "k-", lw=1, label="closed form")
    ax.plot(ratio_points, solver_points, "o", mfc="none", label="solver (sexyefdy)")
    ax.set_xlabel("ratio $r$")
    ax.set_ylabel(r"grind $d/d_\mathrm{ref}$")
    ax.legend()
    chart_col.pyplot(fig, alt="The solver's points lie on the closed-form curve for every ratio.", width=600)
    plt.close(fig)
    chart_col.caption("Calls `Recipe.predict` once per ratio. The solver's points lie on the closed-form curve.")
    st.markdown(
        rf"""
**Solver against the closed form.**
$\dfrac{{d}}{{d_\text{{ref}}}}=\dfrac{{m}}{{m_\text{{ref}}}}\sqrt{{\dfrac{{r}}{{r_\text{{ref}}}}\dfrac{{t_\text{{ref}}}}{{t}}}}$
gives **{closed_form(ratio):.4f}**, the solver gives **{prediction.grind_ratio:.4f}**.

**Time check.** The predicted puck, solved again, gives the target output in **{solver_time:.2f} s** (target {time:g} s).
"""
    )

# ---------------------------------------------------------------- the physics and the code, for the curious
with st.expander("For the curious: the physics and the code"):
    # 👾 explains what cancels, and why the page asks so little
    st.markdown(
        r"""
Darcy flow through the puck, solved with sexyefdy.

**What it gives**

- $d/d_\text{ref}$: how much coarser (above 1) or finer (below 1) the grind must be than the test shot's.
- At the same dose this is $\sqrt{\dfrac{r}{r_\text{ref}}\dfrac{t_\text{ref}}{t}}$, and at the same ratio and time it is $m/m_\text{ref}$.
- The solver check: the predicted puck is solved again, and the time to the target output should equal the target time.

**Why it asks so little.** The basket size, the puck height, the pump pressure, the water's viscosity and the bean's
$C$ all cancel from $d/d_\text{ref}$. The solver still runs on a stand-in 58 mm basket at 9 bar, which doesn't change the answer.

**The suggested setting** assumes the dial number $s$ is proportional to grain size, so
$\dfrac{s}{s_\text{ref}}=\dfrac{d}{d_\text{ref}}$. Grinders don't all map dial steps to sizes that way (many have an
offset, or steps that aren't even), so the size ratio is the solid answer and the setting is a first try.

**What each part calls** (all in `src/models.py`)

| Step | Code |
|---|---|
| Test shot | `Experiment(dose, porta_filter, bean, grind_setting, tamp_height, output, flow_time)` |
| Calibrate $k_0$ to the shot | `Experiment.calibrate()` → `Bed.with_flow_rate()` → `Bed.solve()` (sexyefdy) |
| Shot you want | `Recipe(dose, ratio, time)` |
| New grind | `Recipe.predict(reference)` → `Prediction.grind_ratio`, `.bed` |
| Time check | `prediction.bed.solve(pressure).time_to(output)` → `Flow.time_to()` |

**Assumptions.** Same bean and tamp (same packing and bulk density), the same pressure, the shot taken as steady, a puck
that changes only with height (no channelling), and 1 g of espresso as 1 ml. A test shot far off the target leans hardest
on these: a very fast shot may be channelling, and a big grind change makes more fines. The full derivation is in
`study/main_derivation.ipynb`.
"""
    )
