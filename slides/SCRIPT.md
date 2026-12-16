# Talk script: a model, its checks, and the miss

A beat-by-beat plan for the deck, rebuilt around the real shots from 2026-12-15. Each beat has three parts:

- **Screen:** what the animation does, start to end. Every motion stands for a physical quantity; nothing moves just for decoration.
- **Say:** the spoken line, for the `<aside class="say">`.
- **Rubric:** which grading point the beat covers (formulate, methods, verify, interpret, limitations).

A title card, ten beats up to shot three, then two beats on why it might have missed, and a thank-you. Beat numbers count the title as 1. The cold open plays right after it, so in the browser (`#n`) every beat from the problem on sits one slide later. Every tap (arrow key or click) is one animation step, and nothing new appears on a timer. Math is seamless: a term that carries over glides from where it was into its place in the next equation, also from the end of one slide into the next (Darcy from 3 into 4, $k = Cd^2$ from 6 into 7, the grind ratio from 7 into 8). At a slow pace, the whole talk runs about 9 to 10 minutes.

## What changed

The app's prediction missed. It said setting 12.4 would give 34 g in 30 s. The shot gave 54 g in 16.6 s. The talk is built as model, then checks, then experiment, so each part maps onto the rubric:

1. **Model.** The derivation explains where 12.4 came from.
2. **Verification.** The FVM solver against exact solutions: a uniform puck (error at round-off) and a puck whose $k$ changes with depth (error falls as $\Delta z^2$, second order). This checks the code, not the physics.
3. **Calibration.** Two shots fit the model's two unknowns. They are inputs, not evidence.
4. **Validation.** Shot 3, which the model never saw, is the one real test, and it misses.
5. **Two unproven hypotheses**, each with the test that would check it, then the next step: test them and build a better model.

The verification numbers come from running `src/models.py`: the uniform case matches the straight line to about $10^{-13}$ at 10 and at 120 cells. For $\hat k(s) = 0.5 + s$, the exact effective permeability is $k_0/\ln 3$, and the error falls by a factor of 4 every time the cell count doubles, from 10 to 160 cells.

## How explainer videos are built, and what this script takes from them

- **Show the expectation, then break it.** In Derek Muller's physics-education research, videos that state a misconception and then take it apart taught more than clear explanations alone. Here the audience gets to believe the straight line just like I did. Then shot 3 lands somewhere else.
- **Every visual carries a piece of the math.** This is Grant Sanderson's rule, and the deck's own. The $s$ against $x$ plot from calibration is where shot 3 lands.
- **One reveal per beat.** Each beat adds a single new thing to the screen.
- **Works with the sound off.** The clips are muted and the scale is hard to read on camera, so measured numbers appear as cards next to the clips.

## The three clips

| Clip | Shot | Measured | Usable footage (raw time) | Suggested speed |
|---|---|---|---|---|
| `calibrate_10point0_flow.MOV` (70 s) | Calibration 1, setting 10 | 18.3 g in, 14.7 g out, 52 s | Drips clearly visible from about 40 s to 65 s. The pitcher is lifted by hand from about 15 s to 35 s. | Same speed as clip 2 when shown side by side (see beat 9) |
| `calibrate_18point6_flow.MOV` (19 s) | Calibration 2, setting 18.6 | 16.0 g in, 56.0 g out, 9 s | Thick, shaking stream from about 9 s to 15 s. Ends on a scale close-up at about 18 s. | 4× |
| `predict_12point4_flow.MOV` (21 s) | Shot 3, setting 12.4 | 17.0 g in, 54 g out, 16.6 s | Stream clearly visible from about 15 s to 21 s. A hand covers the cup from about 7 s to 15 s. | 4× |

I sampled frames every 1.5 to 5 s, so these timings are approximate. Check the cut points in an editor.

---

## Title card

**Screen.** *Predicting the Espresso Grind*, then Juliano Dharmadji · B12202031, then the repo link.

**Say.** "Hi, I'm Juliano. This project is about finding the right espresso grind with as few test shots as possible."

**Rubric:** none, just the opening · about 10 s

## Cold open

**Screen.** Plays by itself, no taps, about 17 s. The dial turns to a setting and the grinder drops grounds into the portafilter, smaller grains at a fine setting and bigger ones at a coarse setting. The portafilter locks into the group, and the shot pours while the machine's display counts the seconds. Every shot stops at the same yield, so only the time changes: at a fine setting the shot drips, at a coarse one it runs in a thick stream. The cup flies to a shelf with its setting and its time: 8 at 58 s ✗, 14 at 13 s ✗, 10 at 44 s ✗, 13 at 19 s ✗, and 11.5 at 30 s ✓. Each try runs faster than the last, and the hopper empties a little each time. It ends on $5 \times 18\text{ g} = 90\text{ g}$.

**Say.** "Every new bag of beans starts like this. Pick a setting, grind, pull the shot, wait, and it's wrong. Turn the dial, try again. Five shots, ninety grams of coffee, to find the one setting that runs thirty seconds."

**Rubric:** none, the hook · about 20 s

## 2. The problem

**Screen.** One move per tap.

The trial-and-error row of cups now lives in the cold open, so this slide starts at the rig.

1. The rig, still and empty. $d_1, m_1$ appear at the basket and a grinder dial fades in at the bottom left.
2. The dial turns under its pointer to $s_1$.
3. The test shot pours and the timer runs, stopping at 28 s.
4. $r_1 m_1$ appears by the cup and $\Delta t_1$ under the timer.
5. $d = ?$ appears at the top left.
6. The four test-shot labels fly into $d\big(d_1, m_1, r_1 m_1, \Delta t_1;\ rm, \Delta t\big) = ?$, then the targets $rm$ and $\Delta t$ fade in.
7. The dial turns on from $s_1$ to $s$, and the "?" becomes $\to s$.
8. $rm$ and $\Delta t$ fly down to the cup and the timer. The cup is empty again and the timer reads zero.
9. The shot pours, the timer stops at 30 s, and *Hopefully* fades in above it.

**Say.** "Instead, I pull one test shot at setting $s_1$: grind $d_1$, dose $m_1$ in, $r_1 m_1$ out, in $\Delta t_1$. What grind $d$ gives the shot I want? The machine sets the pressure: $\Delta p$ on top, zero at the outlet."

"So the grind I want depends on the test shot, and on what I want out: $rm$ in $\Delta t$. Turn the dial from $s_1$ to that setting $s$, pull the shot. The timer stops right at $\Delta t$. Hopefully."

**Rubric:** formulate · about 60 s

## 3. Puck, Darcy

**Screen.** The current *puck* scene: a 58 mm basket in true proportions. Water enters at the top as evenly spaced arrows of equal length. They pass through the puck and leave at the outlet with the same spacing and length, because $u$ is uniform. $Q = uA$ appears as the arrows sweep across the basket's area.

**Say.** "Espresso is just water going through a porous medium. Darcy: $u = -\frac{k}{\mu}\frac{dp}{dz}$, with $k$ permeability, $\mu$ viscosity, $p$ pressure. Flow out is $Q = uA$."

**Rubric:** formulate · about 35 s

## 4. Rod

**Screen.** The current *rod* scene, one move per tap.

1. Darcy glides over from beat 3, and $\frac{d}{dz}u = 0$ appears below it, beside the arrows for water in and water out.
2. Darcy's right side glides into the $u$ slot: $\frac{d}{dz}\left(\frac{k}{\mu}\frac{dp}{dz}\right) = 0$.
3. The puck's colour turns into a temperature map, in place, and the equation crossfades to $\frac{d}{dx}\left(k\frac{dT}{dx}\right) = 0$. Then the rod lies down along $x$, hot end on the left, thins to rod proportions with insulation along both sides, and a flame fades in under the hot end.

**Say.** "Water in equals water out, so $\frac{du}{dz} = 0$. Put Darcy in for $u$, and the minus sign drops, because the right side is zero. That's pure diffusion, the same equation as heating an insulated rod. It's our first homework."

**Rubric:** methods, because it says why FVM diffusion is the right tool · about 30 s

## 5. Solver, the exact line, and verification

**Screen.** The current *solver* scene. The rod splits into finite-volume cells. Dots appear at the cell centres, tracing $p(z)$. On the second tap, one cell $i$ lights up between $i-1$ and $i+1$, and the discrete balance appears: $\Gamma_{i+\frac12}\frac{p_{i+1}-p_i}{\Delta z} - \Gamma_{i-\frac12}\frac{p_i-p_{i-1}}{\Delta z} = 0$, with the face value as a harmonic mean, $\Gamma_{i+\frac12} = \frac{2\Gamma_i\Gamma_{i+1}}{\Gamma_i+\Gamma_{i+1}}$, $\Gamma = k/\mu$. On the third tap, the exact straight line draws through the dots, and Darcy appears beside it. On the fourth tap, $dp$ and $dz$ turn into the line's rise and run, $\Delta p$ and $H$, and glide into $u = -\frac{k\,\Delta p}{\mu H}$. On the fifth tap, a card with two rows:

- $k = k_0$: $\varepsilon \approx 10^{-13}$ ✓
- $k = k(z)$: $\varepsilon \propto \Delta z^2$ ✓

**Say.** "A real puck might not be uniform: fines can settle, so $k$ may change with depth. So I built the solver for that general case, cell by cell. On each cell, flux in equals flux out, with the harmonic mean of $k$ on the faces, like resistances in series. For a uniform puck there's also an exact solution: a straight line. Its slope $\frac{dp}{dz}$ is just $\Delta p$ over $H$, so Darcy gives $u = -\frac{k\,\Delta p}{\mu H}$. That makes the first check, verification. The solver lands on the exact line to round-off. But a straight line comes out exact on any grid, so I also gave it a puck whose permeability changes with depth, which still has an exact answer. There the error falls with the square of the cell size, as a second-order scheme should. I'll need that case at the end."

**Rubric:** methods (the scheme and why: built for $k(z)$, harmonic faces) and verify (solver against two exact solutions, with the convergence order) · about 65 s

## 6. Finer grind, slower water

**Screen.** The current *beds* scene. Two puck cross-sections side by side, one with coarse grains and one with fine. The gaps between grains glow as tubes, wider on the coarse side. Each tube's flow-speed arrow scales with the tube's radius squared. Then $r \propto d$ and $k = f(\phi)\,d^2 = Cd^2$ appear.

**Say.** "Finer grind, slower water. The gaps between grains are like tiny tubes. A wider tube means faster water, because the walls that slow it down are further away. Same packing with bigger grains scales the gaps up too. So $k$ goes as $d^2$, times a factor that depends only on the porosity $\phi$, the empty fraction of the puck. My model holds porosity constant, so that factor becomes the constant $C$. For the prediction I take $k$ uniform through the puck, so everything has a closed form."

**Rubric:** formulate, with the closure model and its reason · about 40 s

## 7. Put the pieces together

**Screen.** One tap per move. Terms that carry over glide from their place in one equation to their place in the next.

1. Three equations side by side: $Q = uA$, $u = \frac{k\,\Delta p}{\mu H}$ and $k = Cd^2$.
2. $Cd^2$ slides out of $k = Cd^2$ into the $k$ slot of $u$.
3. The pieces of $u$ slide into $Q$: $Q = \frac{Cd^2\,\Delta p\,A}{\mu H}$.
4. The cup side appears below it: $Q = \frac{V}{\Delta t} = \frac{rm}{\rho\,\Delta t}$.
5. Both sides meet in the middle: $\frac{rm}{\rho\,\Delta t} = \frac{Cd^2\,\Delta p\,A}{\mu H}$.
6. The test-shot copy appears above it, with test-shot values in orange.
7. Divide: $\rho$, $C$, $\Delta p$, $A$ and $\mu$ are struck out one by one.
8. What's left: $\frac{d}{d_1} = \sqrt{\frac{(rm/r_1 m_1)(H/H_1)}{\Delta t/\Delta t_1}}$.
9. The equations clear. Two pucks grow with their dose, beside $\rho_\text{b} = \frac{m}{AH} \implies \frac{H}{H_1} = \frac{m}{m_1}$.
10. The grind ratio lands: $\frac{d}{d_1} = \frac{m}{m_1}\sqrt{\frac{r}{r_1}\frac{\Delta t_1}{\Delta t}}$.

**Say.** "Now put the pieces together. Flow out $Q = uA$, Darcy across the puck (the minus sign is just direction), and $k = Cd^2$. Put $k$ into $u$, then $u$ into $Q$. From the cup, $Q$ is volume out over time, $\frac{rm}{\rho\,\Delta t}$. Set them equal. Write it for the test shot too, and divide: same machine, basket, water, bean and tamp, so everything else cancels. Height follows the dose: same tamp, same bulk density. So the grind ratio is just the scale and the timer."

**Rubric:** formulate · about 70 s

## 8. From the grind ratio to the dial

**Screen.** Two burrs on the left, with the gap $d$ between them. On the right, the grind ratio from beat 7, turned into $s - s_0 = Kx$ one move per tap. Terms glide from one line to the next. Each rearrangement happens with the terms still written out, and only the next tap swaps them for a symbol.

1. The grind ratio: $\frac{d}{d_1} = \frac{m}{m_1}\sqrt{\frac{r}{r_1}\frac{\Delta t_1}{\Delta t}}$.
2. Each shot gathers on its own side: $\frac{d}{m\sqrt{r/\Delta t}} = \frac{d_1}{m_1\sqrt{r_1/\Delta t_1}}$.
3. $d$ moves to the left on its own, both groups still written out: $d = \frac{d_1}{m_1\sqrt{r_1/\Delta t_1}}\,m\sqrt{r/\Delta t}$.
4. The orange group collapses into $c$, right where it was, and $c := \frac{d_1}{m_1\sqrt{r_1/\Delta t_1}}$ fades in below.
5. The white group collapses into $x$, right where it was, and $x := m\sqrt{r/\Delta t}$ fades in beside the $c$ definition.
6. $c$ and $x$ pack together: $d = c\,x$.
7. The burrs close until they touch: $d = 0 \iff s = s_0$. Then $d = g\,(s - s_0)$ appears.
8. The two grinds are set equal and solved for the dial: $s - s_0 = \frac{c}{g}\,x$.
9. Then $c/g$ collapses into $K$, giving $s - s_0 = Kx$, and $K := c/g$ fades in below.

**Say.** "Now turn the grind ratio into something the grinder understands. Gather each shot on its own side. The orange side is the test shot, but it could be any shot, so it's the same number every time. Call it $c$. So the grind size is $c$ times the flow size $x$, read off the scale and the timer. The gap between the burrs sets the grind size. But zero on the dial isn't $d = 0$. That's wherever the burrs touch, $s_0$. If the gap opens in step with the dial, $d = g\,(s - s_0)$. Put the two together: $s - s_0 = Kx$. Two unknowns, so two calibration shots."

**Rubric:** formulate · about 60 s

## 9. The grinder, live

**Screen.** The burrs on the left, a dial under them that I drag with the mouse, and on the right the same plot as beat 10, on the same pixels. Dragging the dial and pressing the button don't advance the slide. Taps anywhere else still do.

1. The burrs, and a **Grind a bean** button above them. Pressing it sends a big bean into the burrs. The burrs shake left and right, the bean shrinks away, and round grounds about as wide as the gap $d$ come out the right side and fall.
2. The dial and the plot appear: dial setting $s$ up, gap $d$ across. Dragging the dial opens or closes the gap, and a dot rides a straight line that starts at $s_0$, where the burrs touch. Press **Grind a bean** again to grind at the new gap, and the grounds come out at the new size.
3. The line and the dot go away, since the gap can't be seen. The axis becomes $x = m\sqrt{r/\Delta t}$, "how coarse it acted", from the scale and the timer.
4. One shot, at setting 10: one dot. A line through it keeps swinging, with faint lines fanned around it. Any line through one point fits.
5. A second shot, at 18.6. The swinging line settles onto the one line through both dots, and "slope $K$" and $s_0$, "burrs touch", appear.

**Say.** "What does the gap do? A bean goes in, the burrs crush it, and what comes out is about as big as the gap, $d$. Turn the dial and the gap opens. Plot the dial against the gap and it's a straight line, starting where the burrs touch, $s_0$. But I can't see the gap inside a grinder. What I can see is how coarse a shot acted, $x$, from the scale and the timer. One shot is one point, and any line through it fits. A second shot pins it down: the slope $K$, and where the burrs touch, $s_0$."

**Rubric:** formulate (what $s - s_0 = Kx$ means) and methods (why two calibration shots) · about 50 s

## 10. Two calibration shots, one line

**Screen.** The two calibration clips play side by side **at the same speed**, so the comparison is fair: setting 10 on the left, 18.6 on the right. The right one gushes and finishes. The left one keeps dripping long after. Under each clip, a card holds its four numbers. Both clips shrink into dots on an $s$ against $x$ plot:

- setting 10 at low $x$
- setting 18.6 at high $x$

A line draws through the two dots and extends down to the axis, where it marks $s_0 \approx 7.5$, "burrs touch". A horizontal tick at the target $x$ (17 g, ratio 2, 30 s) runs to the line, then drops to the dial: **12.4**. A small "solver = formula" check-mark badge appears by the line.

**Say.** "Two calibration shots, one fine, one coarse. They don't test the model yet: they fit its two unknowns. Same speed on both clips: the fine one is still dripping long after the coarse one is done. Each becomes a point. The line through them hits the axis where the burrs touch, and the target sits at 12.4. The app's solver and the closed form both give 12.4, a second check on the code."

**Rubric:** methods (calibration) and verify (solver against the formula) · about 50 s (the clips run under the speech)

## 11. Shot three, at 12.4

**Screen.** The plot stays. A hollow target circle pulses on the line at 12.4. **Hold for a beat: the audience should expect the shot to land there.** Then the `predict_12point4` clip plays in a box at left, at 4×. When it ends, its dot flies to the plot. It lands far to the right of the target, about halfway to the 18.6 dot. A dashed arrow from the target to the real dot shows the miss.

**Say.** "Now validation: a shot the model never saw. I pulled it at 12.4. Where should it land? Right here. Where did it land? Far to the right, about halfway to the 18.6 shot. At 12.4 it ran far faster than the line said. So the flow changes much more between 10 and 12.4 than a straight line through two points can show."

**Rubric:** verify (validation against an independent shot) and interpret · about 45 s

## 12. Why it might have missed: unsteady flow

**Screen.** The heading *Why it might have missed*, then the first hypothesis with its test:

**Unsteady flow at an extreme grind.** Setting 10 dribbled stop-start, not steady Darcy flow. Its point may not belong on the line, and two points always fit one. *Test:* calibrate with two steady shots near the target.

**Say.** "Why did it miss? I have two hypotheses, and neither is proven yet. First, unsteady flow at an extreme grind. Setting 10 is far finer than the target, and it dribbled stop-start. That isn't steady Darcy flow, so its point may not belong on the line, and the line, and 12.4 with it, would be off. With only two points a straight line always fits, so the calibration couldn't warn me. The test: calibrate with two shots near the target, both flowing steadily."

**Rubric:** interpret and limitations · about 30 s

## 13. Porosity may not be constant

**Screen.** The heading *Porosity may not be constant*. Four taps:

1. The two equations the audience already saw, side by side and captioned: $k = Cd^2$ (grind size) and $\frac{H}{H_1} = \frac{m}{m_1}$ (puck height).
2. Under each, the porosity it hides, $\phi$ in red: $C := f(\phi)$, and $\rho_\text{b} = \frac{m}{AH} = (1-\phi)\,\rho_\text{s}$.
3. "Fines and squeezing lower $\phi$ most at fine grinds, and $k$ falls steeply with it. That fits the miss: setting 10 ran too slow, so 12.4 was predicted too slow." *Test:* measure puck height at each setting.
4. "Both unproven. Next: test them, then a better model."

Backup for questions: the general form is $\frac{H}{H_1}\,\frac{\rho_\text{b}}{\rho_{\text{b},1}} = \frac{m}{m_1}$, so "same bulk density" is the step that needs constant $\phi$. Bigger grains alone don't change $\phi$: the gaps grow, but there are fewer of them. The spread of sizes (fines) and compression do.

**Say.** "Second, the porosity may not be constant. Two equations you've seen rest on it: $k = Cd^2$, and height following the dose. The constant $C$ is $f(\phi)$, the porosity factor. And bulk density is just the solid fraction times the density of a coffee grain, so same bulk density means same porosity. One assumption, used twice. Finer grinds break it most. More fines fill the gaps between grains, and fine coffee squeezes more under the tamp and the pressure. Lower porosity makes the puck a bit shorter, but permeability falls much faster. That fits the miss: setting 10 would run slower than $d^2$ says, the line went through that slow point, so it predicted 12.4 too slow, and the real shot ran fast. The test is simple: tamp the same dose at each setting and measure the puck height. If it shrinks at fine settings, the porosity is dropping. And if fines collect at the outlet, I can solve with $k(z)$, which the solver already handles, and which I verified earlier. Both unproven. So that's the next step: test them, and build a better model from what they show."

**Rubric:** interpret and limitations, the assumption traced to the two equations it sits in, with its test · about 75 s

## Thank you

**Screen.** *Thank you*, then Juliano Dharmadji · B12202031, then the repo link.

**Say.** "Thank you. Everything is in the repo."

**Rubric:** none, just the close · about 5 s
