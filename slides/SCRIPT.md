# Talk script: the miss, and why

A beat-by-beat plan for the deck, rebuilt around the real shots from 2026-12-15. Each beat has three parts:

- **Screen:** what the animation does, start to end. Every motion stands for a physical quantity; nothing moves just for decoration.
- **Say:** the spoken line, for the `<aside class="say">`.
- **Rubric:** which grading point the beat covers (formulate, methods, verify, interpret, limitations).

A title card, nine beats up to shot three, then why it might have missed, and a thank-you. Beat numbers match slide numbers, with the title as slide 1. Every tap (arrow key or click) is one animation step, and nothing new appears on a timer. At a slow pace, the whole talk runs about 9 minutes.

## What changed

The app's prediction missed. It said setting 12.4 would give 34 g in 30 s. The shot gave 54 g in 9 s. The talk builds up to that shot without giving it away:

1. The derivation explains where 12.4 came from.
2. Shot 3 is the reveal, and it misses.
3. Two possible reasons, given as possibilities rather than claims, then the honest next step: more research and a better theoretical model.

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
| `predict_12point4_flow.MOV` (21 s) | Shot 3, setting 12.4 | 17.0 g in, 54 g out, 9 s | Stream clearly visible from about 15 s to 21 s. A hand covers the cup from about 7 s to 15 s. | 4× |

I sampled frames every 1.5 to 5 s, so these timings are approximate. Check the cut points in an editor.

---

## Title card

**Screen.** *Predicting the Espresso Grind*, then Juliano Dharmadji · B12202031, then the repo link.

**Say.** "Hi, I'm Juliano. This project is about finding the right espresso grind with as few test shots as possible."

**Rubric:** none, just the opening · about 10 s

## 2. The problem

**Screen.** This is the current *trial* scene: a row of cups, each with a different grind, most of them crossed out. They collapse into a single test shot with four labels: $d_1$, $m_1$, $r_1 m_1$, $\Delta t_1$. An arrow points to a second, empty shot labelled $d$, $m$, $r m$, $\Delta t$, with a "?" on $d$. Two pressure tags appear on the basket: $p(H) = \Delta p$ at the top and $p(0) = 0$ at the outlet.

**Say.** "Finding the grind setting usually takes a lot of trial and error. I pull one test shot: grind $d_1$, dose $m_1$ in, $r_1 m_1$ out, in $\Delta t_1$. What grind $d$ gives the shot I want? The machine sets the pressure: $\Delta p$ on top, zero at the outlet."

**Rubric:** formulate · about 35 s

## 3. Puck, Darcy

**Screen.** The current *puck* scene: a 58 mm basket in true proportions. Water enters at the top as evenly spaced arrows of equal length. They pass through the puck and leave at the outlet with the same spacing and length, because $u$ is uniform. $Q = uA$ appears as the arrows sweep across the basket's area.

**Say.** "Espresso is just water going through a porous medium. Darcy: $u = -\frac{k}{\mu}\frac{dp}{dz}$, with $k$ permeability, $\mu$ viscosity, $p$ pressure. Flow out is $Q = uA$."

**Rubric:** formulate · about 35 s

## 4. Rod

**Screen.** The current *rod* scene. The puck's colour turns from coffee to a pressure colour map, in place. The basket walls thin into insulation, and the puck becomes the rod. $\frac{du}{dz} = 0$ is written once, then $\frac{d}{dz}\left(\frac{k}{\mu}\frac{dp}{dz}\right) = 0$.

**Say.** "Water in equals water out, so $\frac{du}{dz} = 0$. That turns Darcy into pure diffusion, the same equation as heating an insulated rod. It's our first homework."

**Rubric:** methods, because it says why FVM diffusion is the right tool · about 30 s

## 5. Solver, then the exact line

**Screen.** The current *solver* scene. The rod splits into finite-volume cells. Dots appear at the cell centres, one at a time from top to bottom, tracing $p(z)$. A straight dashed line, the exact solution, draws through them. A small gap readout settles to a tiny number. 

**Say.** "Of course, I rushed into the solver: discretized it, solved for $p(z)$ with my FVM code. Silly me, the exact solution is a straight line, $u = -\frac{k\,\Delta p}{\mu H}$. At least the solver agrees with it, which checks the code."

**Rubric:** methods and verify (solver against the exact solution) · about 40 s

## 6. Finer grind, slower water

**Screen.** The current *beds* scene. Two puck cross-sections side by side, one with coarse grains and one with fine. The gaps between grains glow as tubes, wider on the coarse side. Each tube's flow-speed arrow scales with the tube's radius squared. Then $r \propto d$ and $k \propto d^2$ appear.

**Say.** "Finer grind, slower water. The gaps between grains are like tiny tubes. A wider tube means faster water, because the walls that slow it down are further away. Same packing with bigger grains scales the gaps up too. So $k \propto d^2$."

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

## 8. The dial isn't $d$

**Screen.** The current *dial* scene. Two burrs with grains between them, and the gap equal to $d$. The dial turns toward zero, and the gap closes before the dial reaches it. A marker drops where the burrs touch: $s_0$. $x := m\sqrt{r/\Delta t}$ appears under the scale-and-timer icon. Then $s - s_0 = Kx$.

**Say.** "The gap between the burrs sets the grind size. But zero on the dial isn't $d = 0$. That's wherever the burrs touch, $s_0$. Define the flow size $x$, read off the scale and the timer. Then $s - s_0 = Kx$. Two unknowns, so two calibration shots."

**Rubric:** formulate · about 40 s

## 9. Two calibration shots, one line

**Screen.** The two calibration clips play side by side **at the same speed**, so the comparison is fair: setting 10 on the left, 18.6 on the right. The right one gushes and finishes. The left one keeps dripping long after. Under each clip, a card holds its four numbers. Both clips shrink into dots on an $s$ against $x$ plot:

- setting 10 at low $x$
- setting 18.6 at high $x$

A line draws through the two dots and extends down to the axis, where it marks $s_0 \approx 7.5$, "burrs touch". A horizontal tick at the target $x$ (17 g, ratio 2, 30 s) runs to the line, then drops to the dial: **12.4**. A small "solver = formula" check-mark badge appears by the line.

**Say.** "Two shots, one coarse, one fine. Same speed on both clips: the fine one is still dripping long after the coarse one is done. Each becomes a point. The line through them hits zero where the burrs touch, and the target sits at 12.4. The app's solver and the closed form agree."

**Rubric:** methods and verify (solver against the formula) · about 50 s (the clips run under the speech)

## 10. Shot three, at 12.4

**Screen.** The plot stays. A hollow target circle pulses on the line at 12.4. **Hold for a beat: the audience should expect the shot to land there.** Then the `predict_12point4` clip plays in a box at left, at 4×. When it ends, its dot flies to the plot. It lands far to the right of the target, on top of the 18.6 dot, at nearly the same $x$. A dashed arrow from the target to the real dot shows the miss.

**Say.** "So I pulled it at 12.4. Where should it land? Right here. Where did it land? Far to the right: it ran much too fast."

**Rubric:** verify, the honest kind · about 35 s

## 11. Why it might have missed

**Screen.** The heading *Why it might have missed*. One bullet per tap:

1. **Unsteady flow.** The model assumes a steady $Q$. The setting-10 shot dribbled stop-start.
2. **Same packing at every grind.** Assumed, not tested. A finer grind makes more fines, which can fill the gaps.

On the third tap: "Next: more research, and a better theoretical model."

**Say.** "Why did it miss? I think it might be two things. First, unsteadiness: the model assumes the flow is steady for the whole shot, but the fine shot dribbled stop-start. Second, I assumed the same packing at every grind, but a finer grind makes more fines, and they can fill the gaps. Honestly, I need more research, and a better theoretical model."

**Rubric:** interpret and limitations · about 40 s

## Thank you

**Screen.** *Thank you*, then Juliano Dharmadji · B12202031, then the repo link.

**Say.** "Thank you. Everything is in the repo."

**Rubric:** none, just the close · about 5 s
