# Plan a vertical crop

Can both cable cars stay in a vertical shot? Watch the [wide clip](cable.mp4) and the [moving crop](cable-crop.mp4). At one second the cars span 279 pixels. A full-height portrait has room for only 202.5. At two seconds they fit.

![The center crop loses part or all of the orange car at four of five samples. The planned crop follows it and includes the blue car at two and three seconds.](comparison.webp)

## Try it without a key

1. Download [preview.html](preview.html) and [cable.mp4](cable.mp4) into the same folder. Open the HTML file in your browser. The preview works locally with no account or server.
2. Select **1s**. Toggle **Compare fixed center** and **Return to plan**. Move the center from 30% to 46% to see how the first attempt cut into both cars. **Reset** restores the last applied plan.
3. Press **Play**. Try following the other car by pasting the [blue car plan](blue-plan.txt) under **Paste or copy a Nanoodle plan**. Choose **Apply plan**. Compare it with the [missed blue car](blue-miss.txt). The first sample says 44%, yet the blue car is near the 75% mark.
4. Try another scene. Open [harbor.mp4](harbor.mp4) and apply the [ferry plan](harbor-plan.txt). Or open [balloons.mp4](balloons.mp4) and apply the [balloon plan](balloons-plan.txt).

For your own video, [run the recipe](../../recipes/reframe-the-clip.md) with a 16:9 clip longer than four seconds. Name a main subject and optionally one more to keep. Five wide stills and the request go to a vision model. Only use footage you can share. The graph returns five fixed center crops and a text plan. The optional preview above shows the moving crop.

Each percentage locates the portrait's center from the left edge of the source. At **BOTH** the plan expects both subjects to fit. At **WIDE** it prioritizes the first subject. If both matter, fit the full shot with padding. **SOLO** is for one requested subject and **CHECK** calls for manual review. Scrub between the five samples for cuts or fast movement and review everything after four seconds separately.

## How the plans performed

We drew three silent 640×360 clips at 24 fps. Our target was five readable positions from 16% to 84%, the whole main subject inside at all five samples, at least four correct pair decisions and no claim of BOTH that clips either subject. Between samples we moved the center at constant speed. The frame count covers 0 through 4 seconds inclusive.

| Clip and request | Main subject at samples | Correct fit calls | Both inside when possible | Main subject across 97 frames | Mean center error | Cost in USD |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Orange, fixed center | 1/5 | — | — | 29 | — | 0 |
| Orange, direct prompt | 4/5 | 4/5 | 2/2 | 74 | 22.65 px | 0.00052437 |
| Orange, width and edge check | 5/5 | 5/5 | 2/2 | 97 | 2.13 px | 0.0004841025 |
| Ferry, width and edge check | 5/5 | 5/5 | 3/3 | 97 | 2.28 px | 0.000504945 |
| Blue, width and edge check | 0/5 | 3/5 | 0/2 | 0 | 131.34 px | 0.0005166525 |
| Blue, final | 5/5 | 5/5 | 2/2 | 97 | 2.42 px | 0.00056364 |
| Orange, final | 5/5 | 5/5 | 2/2 | 97 | 2.13 px | 0.000578865 |
| Ferry, final | 5/5 | 4/5 | 2/3 | 97 | 8.84 px | 0.0006107325 |
| Red balloon, final | 5/5 | 4/5 | 1/2 | 97 | 7.68 px | 0.0005328225 |

We used one GLM 5.3 Flash call per plan on December 26, 2026, with low reasoning effort, temperature 0.8 and a 1,400 token limit. Only the prompt changed between the first two runs. The extra paragraph gives the portrait width, asks for each subject’s outer edges and checks the rounded center. At one second the model changed its call from BOTH at 46% to WIDE at 30%. We kept this prompt for the new scene and reversed priorities.

The first ferry plan passed. Reversing car priority exposed a scale error. The blue car started at pixel 440 of 640, about 69% across the shot. The model gave 44%, clipping the car. The final prompt adds a conversion from pixels to percent and asks for a check against the quarter marks. It placed the car at 68%. With a fixed center, the blue car would stay fully visible for 66 frames, the ferry for 22 and the red balloon for 39.

**The final plans kept the whole main subject inside for 97 of 97 frames on all four requests.** The model made 18 correct fit calls out of 20. All seven BOTH calls kept both subjects. Two WIDE calls were too cautious. We tested the balloon clip only after choosing the final prompt. The eight model calls cost $0.00431613 in total.

Try fixing those two misses yourself. On the ferry clip move the **0s** sample from 84% to 81% to bring the full lighthouse back. On the balloons clip move **3s** from 59% to 64% to keep both baskets and envelopes. The preview marks manual changes CHECK. After confirming the edges you can change CHECK to BOTH in the plan text. We verified both edits still kept the main subject inside for 97 frames. The table shows the original model answers.

The reference positions come from the drawings. At time `t` in seconds the orange car spans `92 + 101t ± 40` pixels from the left, the blue car `440 − 42t ± 34`, the ferry `548 − 102t ± 54`, the lighthouse `453 ± 22`, the red balloon `148 + 76t ± 39` and the mint balloon `463 − 3t ± 33`. We exclude cables, wake and shore. The ideal center is halfway between the outermost edges of both subjects when they fit, or of the main subject alone otherwise, clamped to the shot edges. Full coverage requires both edges inside the 202.5-pixel window.

These steady, high-contrast paths are easy to follow. A clipped hand, an unexpected turn, a scene change or a misidentified subject can spoil a real shot. We measured framing only. The sample video and browser preview are silent. Costs and results can vary between calls.

## Recheck the evidence

[trials.json](trials.json) holds the prompts, requests, model replies, costs and scores. Run the first command in this directory with Python 3.11 or later to verify the scores offline. The second grades a new plan for these same clips. Choose `orange`, `blue`, `ferry` or `red` to match the main subject. The last needs FFmpeg and ffprobe and writes a new silent portrait preview through the last sample.

```sh
python3 measure.py
python3 measure.py --score orange cable-plan.txt
python3 measure.py --preview cable.mp4 cable-plan.txt my-preview.mp4
```

Replace [cable-plan.txt](cable-plan.txt) with your own five rows from **Vertical crop plan** or the adjusted text in the preview. Use a new output filename. The renderer uses the five centers and ignores the visual cues. Every row becomes a 9:16 crop, including WIDE rows. Add any padding or audio in your editor.
