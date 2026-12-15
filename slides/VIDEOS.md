# Videos in the deck

Three clips, in `slides/videos/`, committed so that the GitHub Pages deck plays them too. Each one is cut from a raw file in `videos/` (not in git), trimmed to the part the slides use, with no audio and a low bitrate, about 17 MB in total.

| File | From | Cut (seconds of the raw file) | Size | Shot |
|---|---|---|---|---|
| `cal10.mp4` | `calibrate_10point0_flow.MOV` | 11 to 71, 960×540 | 9 MB | Calibration, setting 10: 18.3 g in, 14.7 g out, 52 s |
| `cal186.mp4` | `calibrate_18point6_flow.MOV` | 3.5 to 19.5, 1280×720 | 5 MB | Calibration, setting 18.6: 16.0 g in, 56.0 g out, 9 s |
| `shot124.mp4` | `predict_12point4_flow.MOV` | 12 to 21.2, 1280×720 | 3 MB | Shot 3 at the app's setting, 12.4: 17.0 g in, 54 g out, 9 s |

The cuts were made with a short Swift script using AVFoundation, since there's no ffmpeg on this Mac. With ffmpeg, the same cut is:

```
ffmpeg -ss 11 -t 60 -i videos/calibrate_10point0_flow.MOV -vf scale=960:-2 -c:v libx264 -b:v 1.2M -an -movflags +faststart slides/videos/cal10.mp4
```

## Where each clip plays

Each clip's attributes in `index.html` control trimming and speed:

- `data-start` is the second of the file where playback begins.
- `data-end` is the second where it stops (optional).
- `data-rate` is the speed-up.

A clip stops on its last frame. Change these numbers to retime a clip without re-exporting it.

| Slide | Clip | Start | End | Speed | Shown when |
|---|---|---|---|---|---|
| 1, cold open | `shot124` | 0.5 | end | 2× | full screen, on entering the slide |
| 9, calibration | `cal10` and `cal186` | 0, 0 | end | 6×, both the same | side by side, on entering the slide |
| 10, shot three | `shot124` | 0 | end | 4× | step 2, beside the plot |
| 11, the clue | `cal186` and `shot124` | 5, 3.5 | 9.5, 8 | 2× | side by side, each freezing mid-stream |
| 14, close | `shot124` | 8.9 | end | 1× | full screen, dimmed (effectively a still) |

I picked the start times from frames sampled every 1.5 to 5 s, so they're approximate. On slide 9, both clips should start near their button press, so the same speed-up gives a fair comparison. Nudge `data-start` if one starts late.
