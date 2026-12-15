# Presentation plan (3 minutes, big audience, ~2026-12-16)

This is Juliano's plan, in his order.

1. **Coffee video.** Show how dialling in works in practice, and say what I want: the grind for a new dose, at the same ratio, time and pressure.
2. **The story.** How I realised the solver isn't really necessary: in 1D the flow $u$ is the same at every height, so the known pressure gives $u$ directly, and the law $d/d_\text{ref}=m/m_\text{ref}$ falls out by hand.
3. **Varying k doesn't matter.** Show by simulation that a non-uniform bed gives the same grind answer. This is where the solver gets its (joking) justification.
   - Plot: grind against dose for a uniform bed, a compacted bed (tight bottom) and a fixed fines skin. Uniform and compaction sit on the same line, and the skin bends away.
   - Uniform and compaction use `Recipe.predict(reference, shape=...)`. The skin's shape changes with $H$, so solve each height with `Bed.with_flow_rate` and `shape=skin(H)` from the notebook's shapes cell.
   - Claim it precisely: layers change $k$ a lot, but stretching layers don't change $d/d_\text{ref}$.
4. **Quick derivation: the profile is stretchy, so treat k as uniform.** $s:=z/H$, $k=k_0\hat k(s)$, so $\int_0^H dz/k=(H/k_0)\,I$, and $I$ cancels between doses (the Shape of k section).
5. **End.** The grind size used, and a check that the flow rate comes out as needed (the solver's time to the target output). Thank you.

## To do in the next session

- Three-curve plot (step 3): done, Check 7 (V7) in `study/main_derivation.ipynb`.
- Slides or speaker notes for the five steps, timed to 3 minutes.
- Real shot numbers, if Juliano has them, to replace the placeholders for the ending.

## Lines that answer likely questions

- **Why a solver at all?** "It reproduces the exact law, which verifies it. A patchy puck (channelling) has no formula, and that's where it becomes necessary. That's next."
- **Compaction?** "It stretches with the puck: the squeeze always runs from zero at the top to the full pump pressure at the bottom, however tall the puck is."
