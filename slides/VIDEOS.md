# Videos to film

Four clips. Put them in `slides/videos/` with exactly these names. Each slot shows a dashed box with its file name until its file exists.

| File | Slide | What it shows | Plays at |
|---|---|---|---|
| `shot1.mp4` | 11, top left | Calibration shot 1, at dial $s_1$ | 4× |
| `shot2.mp4` | 11, bottom left | Calibration shot 2, at dial $s_2$ | 4× |
| `app.mp4` | 12, full screen | Screen recording of the app | 2× |
| `shot3.mp4` | 13, left | Shot 3, at the dial the app gave | 4× |

## How the slides play them

- Each clip starts from the beginning when its slide opens and plays **once**. It doesn't loop, so it stops on its **last frame**. End each clip on the frame you want people to look at.
- Sound is muted. Don't rely on audio.
- Clips are sped up (4× or 2×), so film at normal speed. Something that takes the whole shot to happen on camera goes by four times faster on the slide.
- The boxes are 16:9 and the video is cropped to fill them, so film in **landscape, 16:9**, and keep the important parts away from the edges.

## 1. `shot1.mp4` and `shot2.mp4`: the two calibration shots

The same shot twice, at two different grinder settings. The slide plots them as the two orange points.

In frame, readable:
- the **grinder dial** at the start (that's $s_1$ or $s_2$)
- the **scale** under the cup, so the espresso out is visible
- a **timer**, running from when you start the pump

Write down for each shot: dial setting, coffee in (g), espresso out (g), time (s). These are what you type into the app, and they can replace the illustrative points on slide 11's graph.

End on: the scale and timer once the shot has stopped.

## 2. `app.mp4`: the app doing the rest

A screen recording of the app (`app.py`) in a desktop browser window, in this order:

1. **Your test shot:** coffee in, espresso out, time, and the grinder setting you used.
2. **The shot you want:** out per gram of coffee, and time.
3. **Where your burrs touch:** pick the option for the second shot and enter shot 2's dial, coffee in, espresso out and time.
4. **Your answer:** let the suggested grinder setting appear.

End on: the answer, held still for a moment.

Tip: set the browser zoom so the text reads at full screen on the projector. It plays at 2×, so type at a calm pace.

## 3. `shot3.mp4`: shot three, at the app's setting

Same framing as the calibration shots: dial, scale and timer in view.

In frame, readable:
- the dial turned to the **setting the app gave**
- the scale and timer through the whole shot

Write down: espresso out (g) and time (s). They fill slide 13's card (target → actual), where the dashes are now; the target is what you asked the app for.

End on: the final scale and timer reading.

## Export

Phone footage is large. Shrink each clip to H.264 with no audio track, so it loads fast and starts instantly:

```
ffmpeg -i input.mov -vf scale=1920:-2 -c:v libx264 -crf 26 -preset slow -an -movflags +faststart slides/videos/shot1.mp4
```

Change the input and output names for each clip. 1920 wide is plenty for `app.mp4`, the largest box; the shot clips can use `scale=1280:-2`.

## After filming

- [ ] Four files in `slides/videos/` with the names above
- [ ] Slide 13's card: replace the dashes with target and actual (espresso out, time)
- [ ] Optional: replace slide 11's illustrative points with the real $s_1$, $s_2$ and their $x$
- [ ] Play slides 11–13 in the browser and check each clip ends on the right frame
