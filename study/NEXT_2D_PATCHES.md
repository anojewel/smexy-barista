# Next: a patchy 2D puck, where the solver is necessary

**Only after** the core aliens are cleared (Q1, D1–D3, G1, R1–R3). The presentation comes first.

## Why

A 1D steady bed always reduces to an integral, so there the solver is only verification. A puck that is patchy across the basket has no formula: the flow lands somewhere between two bounds, and only the solver says where.

- All in series (layers): $k_\text{eff}$ = harmonic mean. This is the slowest case.
- All in parallel (straws): $k_\text{eff}$ = arithmetic mean. This is the fastest case.

## The model

- Split the puck into patches. Each patch is a few grains across, drawn at random from the grain count.
- Each patch gets its own Sauter mean, and from it $k = C\,d^2$.
- The one new knob is the **patch width in grains**. Measured in grains, it zooms with the grind, the same as $C$ (the zoomed-copy assumption).

## Calibrating it

- The average flow of repeat shots gives $C$.
- How much those shots scatter gives the patch width. One shot can't separate the two.

## Steps

1. Read `sexyefdy/CLAUDE.md`. Restore the 2D solver from sexyefdy commit `e43cc75` (`src/fvm.py`, `notebooks/diffusion_2d.ipynb`) on a new branch, and re-run its check.
2. Add the 2D outlet flux: $Q$ is the sum of the fluxes through the bottom faces.
3. Build the patchy puck from the grain count. The input is the patch width in grains.
4. **Bounds slide:** for one puck, the series bound, the parallel bound and the solver, and the grind each one predicts.
5. **Sweep the patch width,** from a few grains up to visible clumps:
   - the spread of $Q$ over many pucks,
   - whether $d/d_\text{ref}$ against $m$ bends away from $d\propto m$.
6. Calibrate from repeat shots: $C$ from their average, the patch width from their scatter.

## Expect an examiner to ask

For a puck that is random in the same way in every direction, with grain sizes spread in a bell shape on a log scale, $k_\text{eff}$ is about the geometric mean. That's a shortcut with no solver. Clumped fines or a looser ring at the wall break it, so show one case like that.
