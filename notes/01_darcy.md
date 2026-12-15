# Darcy's law: cheat sheet

## The story in 5 lines
1. Blob of water in the puck, Newton: **mass × acceleration = pushes**. Pushes: pressure, water stickiness, coffee friction. Plus: **what flows in flows out** (water can't be squeezed).
2. Coffee friction is **not derived**: Darcy measured it in 1856 (sand filters, Dijon). Friction $\propto$ speed. Accepted from experiment.
3. Compare sizes per m³ of water: pressure $\approx 6\times10^{7}$, friction $\approx 6\times10^{7}$ (they cancel), mass × acceleration $\le 0.15$, stickiness $\le 0.002$. The last two are about $10^{-9}$ of the others, so drop them.
4. Why mass × acceleration is tiny: water moves at a steady ~1.5 mm/s through a uniform bed, so its speed barely changes.
5. What's left: **pressure push = coffee friction**.

## The formula

$$\frac{\Delta p}{L} = \frac{\mu}{k}\,u
\quad\Longrightarrow\quad
\boxed{u = \frac{k}{\mu}\,\frac{\Delta p}{L}}$$

| Symbol | Meaning |
|---|---|
| $u$ | speed of the water through the puck |
| $k$ | how open the coffee is (finer grind = smaller $k$), calibrated from a real shot |
| $\mu$ | stickiness of water |
| $\Delta p$ | total pressure drop across the bed (9 bar) |
| $L$ | bed height. **Dose lives here** (more coffee = taller bed) |

Grind enters through $k \propto d^2$ ($d$ = grain diameter, Kozeny–Carman, from experiment).

## Read it like a dial

| Change | Flow speed $u$ |
|---|---|
| $k$ halves (finer grind) | halves |
| $\Delta p$ doubles | doubles |
| $L$ doubles (twice the dose) | halves |

## The dose → grind result
**To redo:** the starting assumption below ("same speed") does not match the proposal (fixed 1:2 ratio and 30 s). 30 g dose means 60 g out. Do not quote the $\sqrt2$ result yet.

Keep the same speed with twice the dose: $L\to 2L$, so $k\to 2k$, so $d^2 \to 2d^2$:

$$d_{\text{new}} = \sqrt{2}\,d \approx 1.41\,d \qquad (300\ \mu\text{m} \to 424\ \mu\text{m})$$

Double the dose needs only about 40% bigger grains, which is why the proposal says "slightly coarser".

## Things to remember to say in the report
- Darcy's friction law and $k \propto d^2$ come from **experiment**, not derivation.
- Dropping terms is justified by the **size comparison** above. The full NS + drag version is a possible extra check.
- Side walls: Darcy can't do no-slip, so use **no flow through the wall** instead.
- Numbers above are placeholders. Recompute with the real basket, dose and shot.
- The permeability needed for a real 9 bar / 30 s shot is far smaller than grain size alone predicts (fines, compaction). That's why we calibrate.

## What flows in flows out (one thin slice)
**Conservation of mass** (accepted from experiment): change of water in the slice $=$ in $-$ out. Three model assumptions make the left side zero (state them in the report):

| Assumption | Size / limitation |
|---|---|
| Pores full | ignores the wetting stage at the start of the shot |
| Grains rigid | no swelling or compaction |
| Water incompressible | volume change $\approx 4\times10^{-4}$ at 9 bar |

Then $u_{\text{in}}A = u_{\text{out}}A$, so
$$\frac{du}{dx}=0:$$
**the same $u$ in every layer, at every instant.** No time marching: change the pump pressure and the flow changes in all layers at once (steady snapshots).

**Consequence:** with the same $u$, Darcy gives $\Delta p_{\text{slice}} = \dfrac{\mu u}{k}\Delta x$. A layer with half the $k$ takes double the pressure drop.

**Notation:** $\Delta p$ total drop (9 bar), $\delta p$ drop across one slice, $\Delta x$ slice thickness, $x$ depth below the top.

**Uniform bed check.** $k\,\delta p=\mu u\,\Delta x$ is the same for every slice, so equal slices take equal drops. With $p(0)=\Delta p$ and $p(L)=0$:
$$p(x)=\Delta p\left(1-\frac{x}{L}\right),\qquad u=\frac{k}{\mu}\frac{\Delta p}{L}\ (\text{Darcy again}),\qquad Q=uA=\frac{kA\,\Delta p}{\mu L}$$
Straight line, 4.5 bar halfway down. This is the solver's first test.

## The slice equations (uniform $k$)
Store one pressure $p_i$ at the **middle** of slice $i$. Darcy between neighbours: $k(p_{i-1}-p_i)=\mu\,u_{i-1/2}\Delta x$. In = out ($u_{i-1/2}=u_{i+1/2}$) gives

$$p_{i-1}-2p_i+p_{i+1}=0\quad(\text{each } p_i \text{ is the average of its neighbours}).$$

Top slice: the 9 bar sits at the top **face**, only $\Delta x/2$ from $p_1$, so that face is twice as strong:
$$2(9-p_1)=p_1-p_2 \;\Rightarrow\; 18-3p_1+p_2=0.$$
(Wrong first try, $9-2p_1+p_2=0$, fails the straight-line test: it treats the boundary as a full $\Delta x$ away.)

**Check:** for $N=3$ the exact pressures are $7.5,\,4.5,\,1.5$ bar (slice middles at $L/6,\,L/2,\,5L/6$). Any correct equation must give 0 on them.

Heated-rod analogy: $p\leftrightarrow T$, $u\leftrightarrow q$, $k/\mu\leftrightarrow\kappa$. Same steady 1D diffusion problem.

Bottom slice: $p_2-3p_3=0$. For $N=3$ (slice 1 with the 9 bar moved to the right side):
$$A=\begin{pmatrix}-3&1&0\\1&-2&1\\0&1&-3\end{pmatrix},\quad \mathbf b=\begin{pmatrix}-18\\0\\0\end{pmatrix},$$
tridiagonal, so TDMA applies. Same system as the `siefdi` rod code (flipped sign).

## Different $k$ in different slices
The path from the middle of slice $i$ to the middle of slice $i+1$ is half a slice of $k_i$, then half a slice of $k_{i+1}$, with the same $u$ (**series**, drops add). Drop across a layer $=\mu u\cdot\text{thickness}/k$. $k_{\text{face}}$ is the single $k$ that gives the same total drop over $\Delta x$:
$$\frac{\Delta x/2}{k_i}+\frac{\Delta x/2}{k_{i+1}}=\frac{\Delta x}{k_{\text{face}}}\;\Rightarrow\;\frac{2}{k_{\text{face}}}=\frac1{k_i}+\frac1{k_{i+1}},\quad k_{\text{face}}=\frac{2k_ik_{i+1}}{k_i+k_{i+1}}$$
Harmonic mean. Check: $k=1,2\to 4/3$ (not the plain average 1.5). Channeling would be the **parallel** case (flow splits, same drop).

**Tight layer controls the flow.** $k_i=1$, $k_{i+1}=0.001$: $k_{\text{face}}\approx0.002$ (close to the small one), while the plain average would say $0.5$ (250$\times$ too high). One thin layer of fines throttles the whole bed, like one big resistor in a series circuit. Report sentence.

**Wall faces:** the path from the inlet to the middle of slice 1 lies inside slice 1 only, so no averaging: use $k_1$ over $\Delta x/2$ (bottom: $k_N$). Interior faces use $k_{\text{face}}$ over $\Delta x$.

## Darcy in `sexyefdy` terms
Darcy gives the flux, mass conservation makes it a diffusion equation:
$$\nabla\cdot\left(\frac{k}{\mu}\nabla p\right)=0$$
| `Diffusion` | Espresso |
|---|---|
| field $\phi$ | pressure $p$ |
| coefficient $\Gamma$ | $k/\mu$ |
| wall values | 9 bar top, 0 bottom |

**Checked (2026-12-12):** the existing `Diffusion` + `thomas()` already solves the uniform 1D bed ($N=3$: 7.5, 4.5, 1.5).

**Grind size** only changes $\Gamma$: $d \to k$ (Kozeny–Carman, $k=Cd^2$, $C$ calibrated) $\to \Gamma=k/\mu$. That conversion is coffee code (this repo).

**Build order**
1. Uniform 1D (works already).
2. One $k$ per cell in 1D: harmonic mean in `conductances()`. Still linear Darcy, since $k$ depends on position, not on $p$ or $u$.
3. 2D: new matrix assembly (TDMA no longer applies). Uniform $k$ must reproduce the 1D answer.
4. Random $k$ map on the 2D grid.

## Tamping
Tamping squeezes out the empty space (porosity $\varepsilon$ drops), so $L$ shrinks and $k$ drops, with $d$ unchanged. Kozeny–Carman has $\varepsilon$ in it:

$$k = \frac{d^2\,\varepsilon^3}{180\,(1-\varepsilon)^2}$$

**Plan:** don't model it. Keep the tamp the same in every real shot, let the calibration constant absorb it, and say in the report that tamp pressure is held constant (possible extension: make $\varepsilon$ a variable).

## Parked (curious, not blocking)
Where Darcy's law comes from inside the pores: slow flow between grains is Stokes flow (linear), and averaging it over many grains forces "speed $\propto$ pressure push", with $k$ set by the pore geometry. Revisit as a 15-minute conceptual version after the 1D solver works. Full proof (volume averaging / homogenization) is not needed for the report.
