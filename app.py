""" Dial in a new bean: a calculator for the grind that gives the shot you want, from one test shot.

Run from the repo root:
    .venv/bin/streamlit run app.py
"""
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

# 👾 Dial: the grinder's zero
from src.models import PortaFilter, Bean, GrindSetting, Experiment, Recipe, Dial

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

# 👾 the two ways to give the dial's zero
KNOW_ZERO = "I know it"
SECOND_SHOT = "Find it from a second test shot"


# 👾 a dial number, or None for blank or anything that isn't a finite number ("inf" parses)
def parse_setting(text):
    try:
        number = float(text.strip().replace(",", "."))
    except ValueError:
        return None
    return number if np.isfinite(number) else None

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
    # 👾 tenths shown: format only changes the display, so "%.0f" showed 24.5 s as a whole number
    ref_time = c3.number_input("Time (s)", 5.0, 90.0, 24.0, 1.0, format="%.1f",
                               help="How long the shot ran.")
    dial = st.text_input("Grinder setting you used (optional)", placeholder="e.g. 15",
                         help="Enter the number on your grinder to get a suggested new setting.")
    # 👾 which way the dial counts: only the suggested setting depends on it
    inverted = st.toggle("Higher numbers grind finer on my grinder",
                         help="Most grinders grind coarser as the number goes up. Switch this on if yours "
                              "goes the other way.")
    st.caption("It doesn't have to taste good: it only shows how this coffee flows at this grind.")

    st.subheader("2. The shot you want", anchor=False)
    c1, c2, c3 = st.columns(3)
    ratio = c1.number_input("Out per gram of coffee", 0.5, 5.0, 2.0, 0.1, format="%.1f",
                            help="2 means twice as much espresso as coffee, a common place to start. "
                                 "Higher is lighter, lower is stronger.")
    # 👾 tenths shown, like the test shot's time
    time = c2.number_input("Time (s)", 5.0, 90.0, 30.0, 1.0, format="%.1f", key="target_time",
                           help="25 to 30 s is a common place to start.")
    # 👾 the target dose follows the test dose until you change it. A keyed widget keeps its first value
    # and ignores a new default, so the follow is done by hand in Session State, before the widget is drawn.
    if st.session_state.get("target_dose") in (None, st.session_state.get("followed_dose")):
        st.session_state.target_dose = ref_dose
    st.session_state.followed_dose = ref_dose
    dose = c3.number_input("Coffee in (g)", 5.0, 30.0, step=0.1, format="%.1f", key="target_dose",
                           help="Follows your test shot's dose until you change it.")

# 👾 the right column: the answer on top, the burrs-touch inputs under it (where the reasons were)
with right:
    st.subheader("Your answer", anchor=False)
    answer_box = st.container()
    # 👾 the dial's zero: typed in, or found from a second shot. Neither picked means no suggested setting.
    # The radio and the second-shot help side by side.
    radio_col, pick_col = st.columns([3, 2], vertical_alignment="bottom")
    zero_source = radio_col.radio("Where your burrs touch (to suggest a grinder setting)",
                                 [KNOW_ZERO, SECOND_SHOT], index=None,
                                 help="Grain size grows with how far the dial is from where the burrs touch, "
                                      "not from the printed 0, so the app needs that point to suggest a number.")
    # 👾 beside the radio, level with the second-shot option, and always there so it can help you pick.
    # What to hold fixed and what to change: only the grind may differ, or C and the packing won't cancel.
    pick_col.popover("How to pull the second shot", icon=":material/help:").markdown(
        "**Change only the grind.** Move the dial a few steps from your first shot, either way. Too close "
        "and the two shots look alike; too far and the coffee packs differently.\n\n"
        "**Keep the same:**\n"
        "- the coffee: same bag, same roast\n"
        "- the basket, the tamp and the way you prepare the puck\n"
        "- the machine and its pressure\n\n"
        "**Before you pull it:** after turning the dial, grind a little and throw it away. The first grounds out "
        "are still from the old setting. Then weigh the cup and time the shot as before. The dose can "
        "differ: the app accounts for it.")
    zero_text = second = None
    if zero_source == KNOW_ZERO:
        zero_text = st.text_input("Burrs touch at", placeholder="e.g. 2",
                                  help="With the grinder empty and running, turn finer slowly until you hear "
                                       "the first faint chirp, then read the dial and back off at once. Never "
                                       "grind beans there. If your grinder's 0 is that point, enter 0.")
    elif zero_source == SECOND_SHOT:
        c1, c2, c3 = st.columns(3)
        # 👾 the second dose follows the first, like the target dose
        if st.session_state.get("second_dose") in (None, st.session_state.get("second_followed")):
            st.session_state.second_dose = ref_dose
        st.session_state.second_followed = ref_dose
        second_dose = c1.number_input("Coffee in (g)", 5.0, 30.0, step=0.1, format="%.1f", key="second_dose")
        second_out = c2.number_input("Espresso out (g)", 5.0, 100.0, 40.0, 0.5, format="%.1f", key="second_out")
        second_time = c3.number_input("Time (s)", 5.0, 90.0, 30.0, 1.0, format="%.1f", key="second_time")
        second_dial = st.text_input("Grinder setting for this shot", placeholder="e.g. 12", key="second_dial")
        second = (second_dose, second_out, second_time, second_dial)

# ---------------------------------------------------------------- model
# 👾 same pressure for both shots, so it cancels too; no names, no grain count
def shot(shot_dose, shot_out, shot_time, shot_dial):
    """A measured shot on the stand-in basket, tamped like every other shot here."""
    return Experiment(shot_dose * g, BASKET, Bean(""), GrindSetting("", shot_dial),
                      tamp_height=TAMP_PER_GRAM * shot_dose, output=shot_out * g, flow_time=shot_time)


reference = shot(ref_dose, ref_out, ref_time, dial)
recipe = Recipe(dose=dose * g, ratio=ratio, time=time)
shot_name = "your test shot"

# 👾 the dial's zero: None with the reason why not, until a source gives one
dial_number = parse_setting(dial)
grinder = None
# 👾 None: the headline already asks for where the burrs touch
no_setting_why = None
if zero_source == KNOW_ZERO:
    zero = parse_setting(zero_text)
    no_setting_why = ("Enter where your burrs touch as a number to get a suggested setting."
                      if zero is None else "Enter the grinder setting you used to get a suggested setting.")
    if zero is not None:
        # 👾 inverted
        grinder = Dial(zero, inverted)
elif zero_source == SECOND_SHOT:
    second_shot = shot(*second)
    second_number = parse_setting(second[3])
    no_setting_why = "Enter the grinder setting for both test shots, as numbers, to find where your burrs touch."
    if dial_number is not None and second_number is not None:
        try:
            # 👾 inverted
            grinder = Dial.from_two_shots(dial_number, second_number, reference.grind_ratio_to(second_shot),
                                          inverted)
        except ValueError as reason:
            no_setting_why = f"No suggested setting: {reason}"
    # 👾 answer from whichever shot is closer in grain size to the one you want: the shorter step to extrapolate
    if (abs(np.log(recipe.predict(second_shot).grind_ratio))
            < abs(np.log(recipe.predict(reference).grind_ratio))):
        reference, (ref_dose, ref_out, ref_time, dial), dial_number = second_shot, second, second_number
    shot_name = "your second test shot" if reference is second_shot else "your first test shot"
if dial_number is None and grinder is not None:
    grinder = None
    no_setting_why = "Enter the grinder setting you used to get a suggested setting."


def closed_form(r):
    """d / d_ref from the notebook, for a ratio r and this page's doses and times."""
    return (dose / ref_dose) * np.sqrt((r / reference.ratio) * (ref_time / time))


# ---------------------------------------------------------------- the answer, in the right column
# 👾 drawn into the box above the burrs-touch inputs
with answer_box:
    prediction = recipe.predict(reference)

    change = prediction.grind_ratio - 1
    # 👾 with two shots, name which one the answer is measured from
    now = (f"setting {dial.strip()}" + (f" ({shot_name})" if zero_source == SECOND_SHOT else "")
           if dial.strip() else shot_name)
    # 👾 tenths of a gram, like the table: whole grams rounded 2.5 g down to 2 g
    target = f"aim for **{f'{recipe.output / g:.1f}'.removesuffix('.0')} g** of espresso in **{time:g} s**."
    # 👾 suggested setting: s = s_0 + (d / d_ref)(s_ref - s_0), once the dial's zero s_0 is known
    new_setting = None
    if grinder is not None:
        try:
            new_setting = grinder.setting_for(dial_number, prediction.grind_ratio)
        except ValueError as reason:
            no_setting_why = f"No suggested setting: {reason}"
    # 👾 as many decimals as it takes to differ from your setting (1 to 3): one decimal showed 1 -> 1.0
    setting = ""
    if new_setting is not None:
        for decimals in (1, 2, 3):
            if round(new_setting, decimals) != round(dial_number, decimals):
                break
        setting = f"{new_setting:.{decimals}f}"
    if abs(change) < 0.005:
        direction = None
        st.success(f"### Keep your grind\n{'At ' + now + ': ' + target if dial.strip() else target.capitalize()}")
    else:
        direction = "coarser" if change > 0 else "finer"
        # 👾 no numbers until the burrs-touch point is known: the percentage and the setting both wait for it
        if new_setting is not None:
            st.success(f"### Grind {direction}: try setting {setting}\n"
                       f"About {abs(change) * 100:.0f}% {direction} than {now}. Then {target}")
        else:
            st.success(f"### Grind {direction}\nTo say how much {direction}, as a percentage and a grinder "
                       f"setting, the app needs where your burrs touch: enter it below.")
        # 👾 a big change leans hardest on same bean, same packing: say so here, not only in the expander
        if not 1 / 1.5 <= prediction.grind_ratio <= 1.5:
            st.warning("**A big change, so treat it as a direction, not a setting.** The answer assumes the coffee "
                       "packs the same way at both grinds. A grind this far from your test shot makes a different "
                       "mix of fines, and a test shot this far off may have channelled. Pull a shot closer to what "
                       "you want and enter it as your test shot.")
        # 👾 the zero in words: the grain size counts from where the burrs touch, not from the printed 0
        if new_setting is not None:
            found = (f"Your two test shots put this grinder's zero, where the grain size would shrink to nothing, "
                     f"at about **{grinder.zero:.1f}**"
                     if zero_source == SECOND_SHOT else f"Your burrs touch at **{grinder.zero:g}**")
            st.markdown(f"**How the setting is found.** {found}, and grain size grows in step with the distance "
                        f"from there: twice the distance, twice the size. So {abs(change) * 100:.0f}% {direction} "
                        f"takes {dial_number:g} to {setting}. Treat it as a first try.")
        # 👾 no zero, or one that can't be used: the size answer stands, say what the setting needs
        elif no_setting_why:
            st.caption(no_setting_why)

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
    # 👾 named after the shot the answer is measured from
    ax.axhline(1, color="grey", lw=0.8, ls=":", label=shot_name.replace("shot", "grind"))
    ax.set_xlabel("espresso out per gram of coffee")
    ax.set_ylabel(f"grind size, relative to {shot_name}\n(above 1 is coarser)")
    ax.legend()
    curve_words = (f"How coarse to grind for each ratio, for a {time:g} s shot with {dose:g} g of coffee. "
                   f"A higher ratio needs a coarser grind, since more espresso has to come through in the same time. "
                   f"At {ratio:g} the grind is {prediction.grind_ratio:.2f} times {shot_name.replace('shot', 'grind')}.")
    # alt text; 800 px wide, so the chart text comes out near the page's text size
    st.pyplot(fig, alt=curve_words, width=800)
    plt.close(fig)
    st.markdown(curve_words)
    with st.expander("Show as a table"):
        st.dataframe({"Espresso out per gram": np.round(ratio_points, 2),
                      f"Grind relative to {shot_name}": np.round(solver_points, 3)}, hide_index=True)

with tab_details:
    # 👾 table and chart side by side, the two text checks below them
    table_col, chart_col = st.columns(2, gap="large")
    # 👾 only rows that don't depend on the stand-in basket and puck height
    table_col.markdown(
        rf"""
| | {shot_name.removeprefix("your ").capitalize()} | Shot you want |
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

**The suggested setting.** The dial turns a screw, so grain size grows in step with the distance from the
setting $s_0$ where the burrs touch, not from the printed 0: $d \propto s - s_0$ when higher numbers grind coarser,
and $d \propto s_0 - s$ when they grind finer. Both formulas below divide one distance from $s_0$ by another, so the
sign cancels and they hold for either dial. Then

$$\dfrac{s-s_0}{s_\text{ref}-s_0}=\dfrac{d}{d_\text{ref}} \implies s = s_0 + \dfrac{d}{d_\text{ref}}\,(s_\text{ref}-s_0).$$

One test shot is one point, and a line through one point can have its zero anywhere, so $s_0$ has to come from
outside: typed in, or from a second test shot. Two shots $a$ and $b$ give $g := d_b/d_a$ from their flows, so

$$\dfrac{s_b-s_0}{s_a-s_0}=g \implies s_0=\dfrac{g\,s_a-s_b}{g-1}.$$

This $s_0$ is the zero of the line through your two shots, so it also soaks up what the line leaves out (fines
don't grow with the gap): trust it near those two settings. With two shots the answer is measured from whichever is
closer in grain size to the shot you want; the setting comes out the same from either. Two shots under 5% apart in
$d$ could be timing noise alone, so they don't place a zero, and neither does a coarser setting that flowed finer.

**What each part calls** (all in `src/models.py`)

| Step | Code |
|---|---|
| Test shot | `Experiment(dose, porta_filter, bean, grind_setting, tamp_height, output, flow_time)` |
| Calibrate $k_0$ to the shot | `Experiment.calibrate()` → `Bed.with_flow_rate()` → `Bed.solve()` (sexyefdy) |
| Shot you want | `Recipe(dose, ratio, time)` |
| New grind | `Recipe.predict(reference)` → `Prediction.grind_ratio`, `.bed` |
| Two shots | `Experiment.grind_ratio_to(other)` → $g$, then `Dial.from_two_shots(s_a, s_b, g)` |
| Setting | `Dial(zero).setting_for(s_ref, grind_ratio)` |
| Time check | `prediction.bed.solve(pressure).time_to(output)` → `Flow.time_to()` |

**Assumptions.** Same bean and tamp (same packing and bulk density), the same pressure, the shot taken as steady, a puck
that changes only with height (no channelling), and 1 g of espresso as 1 ml. A test shot far off the target leans hardest
on these: a very fast shot may be channelling, and a big grind change makes more fines.
"""
    )
