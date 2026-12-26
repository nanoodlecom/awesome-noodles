# How tall is a moon rabbit?

[Open the miniature paper scene](../../recipes/scale-check.md) and run the [post office brief](post-office.txt). Read **Cut list** before you reach for a ruler. The rabbit should come just under halfway up the door. How close did the artist get?

| Paper collage | Cutting guide |
| --- | --- |
| [![Scarlet postbox, starry door, parcel and rabbit courier](moon-combined.webp)](moon-combined.webp) | [![Four boxes sharing a baseline, with the door over twice the height of the courier](post-office.svg)](post-office.svg) |

Use the picture to choose colors and details. Print the [guide](post-office.svg) at 100% and measure its 20 mm bar before tracing any boxes. Each rectangle is the space for one flat piece, including its decorations. Align the pieces at the bottom of the backdrop.

| Cutout | Full size in cm | Cut in mm | Left edge in mm |
| --- | ---: | ---: | ---: |
| A · Postbox | 44 × 86 | 37 × 72 | 4 |
| B · Door | 76 × 195 | 63 × 163 | 45 |
| C · Parcel | 36 × 60 | 30 × 50 | 112 |
| D · Courier | 46 × 96 | 38 × 80 | 146 |

At 1:12, the door is 195 × 10 ÷ 12 = 162.5 mm tall. Round to 163 mm. Add the four rounded widths and three 4 mm gaps to get 180 mm. The 188 mm board leaves 4 mm at each end. **KEEP** means the existing board fits.

## Make a different scene

Replace **Scene brief** with [Tidepool Cinema](cinema.txt), or set your own title, scale, board, gap and two to five items in left-to-right order. Give full-size widths and heights in centimetres. The backdrop and spacing are already in miniature millimetres.

| [Cinema collage](tide-combined.webp) | [Cinema guide](cinema.svg) |
| --- | --- |
| [![Paper cinema scene](tide-combined.webp)](tide-combined.webp) | [![Three cutouts on the wider backdrop](cinema.svg)](cinema.svg) |

The cinema asks for 1:18 on a 128 × 140 mm backdrop. Its three widths are 52, 40 and 32 mm. Two 5 mm gaps take the row to 134 mm. **ENLARGE** means the backing needs more room. Here, add 6 mm to its width and keep the 140 mm height.

## Check the numbers

The optional Python tools use the original brief to calculate dimensions independently. **NEED** gives the smallest rectangle that contains everything. **BOARD** keeps each supplied dimension that is big enough. If a spare millimetre cannot split evenly, it goes on the right.

Run the first command from the repository root to check the [saved answers and pictures](trials.json) offline. The second creates a printable guide directly from a brief. Keep the sample format and consecutive letters starting at A. The guide needs a board at least 85 mm wide and pieces at least 8 mm on both sides for readable labels.

```sh
python3 evidence/scale-check/score.py
python3 evidence/scale-check/guide.py evidence/scale-check/cinema.txt > my-guide.svg
```

With a configured provider key, the following run costs credit and saves both the picture and the cut list. The last command checks the new list offline.

```sh
nanoodle-py run graphs/scale-check.noodle-graph.json \
  --input setting.text=@evidence/scale-check/cinema.txt \
  --save-step director --out ./cinema
python3 evidence/scale-check/score.py evidence/scale-check/cinema.txt ./cinema/step-director.txt
```

## What changed on 26 December 2026

Each row represents one live run. The basic prompt asked for the conversion directly. The guided prompt spelled out when to round and how to position the pieces. The revised art instructions emphasized relative height. We checked every width, height, left edge, minimum size, final size and fit decision. A single wrong measurement failed the numeric check. A bare offset still counted as a number. We tracked the word “left” separately.

| Scene and picture | Planner | Art directions | Exact mm | Left labels | Fit | Height error, points | USD |
| --- | --- | --- | ---: | ---: | --- | ---: | ---: |
| [Post office](moon-basic.webp) | Mistral basic | standard | 16/16 | 0/4 | KEEP | 16.7 | 0.01041698 |
| [Post office](moon-steps.webp) | Mistral guided | standard | 16/16 | 4/4 | KEEP | 27.9 | 0.01033441 |
| [Post office](moon-cheap.webp) | Tencent guided | standard | 16/16 | 4/4 | KEEP | 12.6 | 0.01024048 |
| [Post office](moon-proportion.webp) | Mistral guided | proportions | 16/16 | 0/4 | KEEP | 8.0 | 0.01030141 |
| [Post office • chosen](moon-combined.webp) | Tencent guided | proportions | 16/16 | 4/4 | KEEP | 7.5 | 0.01023654 |
| [Cinema](tide-combined.webp) | Tencent guided | proportions | 13/13 | 3/3 | ENLARGE | 4.2 | 0.01021610 |

With the standard art instructions, the guided Mistral and Tencent plans sent identical text to `meta/muse-image-2`. Their pictures differed anyway. After spotting oversized figures, I marked the tops and bottoms by eye and added a second check. For each shorter prop I compared its height relative to the tallest prop with the same ratio in the cut list. The table gives the mean absolute difference in percentage points. Treat it as approximate.

We chose Tencent with the step-by-step calculation and the revised artwork instructions. All four starts had labels and all 16 measurements matched. The run cost $0.0102365435. Relative height error averaged 7.5 points against 16.7 in the first draft. The rabbit still reached about 61% of the door’s height instead of 49%. That difference matters if you trace the picture.

We then tried Tidepool Cinema for the first time at 1:18. All 13 measurements matched. The planner correctly added 6 mm of width without changing the height. The picture showed the booth, popcorn and seat in order, with 4.2 points of average height error. The seat looked wider than the popcorn tub even though the cut list made it narrower. This run cost $0.010216103. The six runs together cost $0.061745929.

We used mistralai/mistral-5-flash and tencent/hy4.1-flash for the two planners. The [prompts](instructions.json) and [saved runs](trials.json) include the model settings, reported costs and marked pixel ranges. Two scenes cannot establish reliability on another design. Check dimensions before cutting. This exercise is for flat paper models only.
