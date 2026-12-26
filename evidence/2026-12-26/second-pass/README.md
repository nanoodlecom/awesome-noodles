# Thirteen new ways to try a noodle

Can you guess an object from a patch of embroidery, get a ferry through the gate or spot a label that belongs on another product? Open the saved results first. The games, previews and printable guides work without a model account.

| [Name the object](../../lens-check/README.md) | [Load three crates](../../float-check/README.md) | [Build a paper set](../../scale-check/README.md) |
| --- | --- | --- |
| [![Close detail of a teal seam](../../lens-check/round-1-1.jpg)](../../lens-check/README.md) | [![The midnight ferry at the dock](../../float-check/dock.webp)](../../float-check/README.md) | [![A tiny lunar post office](../../scale-check/moon-combined.webp)](../../scale-check/README.md) |

We started with [two reviews of all 161 recipes](../ranking/README.md). Of the lowest 32, we [retired 20](../../../experiments/model-checks/README.md) and changed 12. The product poster at #118 also appears in the [Nanoodle gallery](https://nanoodle.com/guide/examples/one-photo-whole-campaign), where a small lettering error mattered. We rebuilt that one in both places. This left **141 recipes** at the end of that review. Earlier graphs and their original instructions remain available.

[Current ranking](../cleanup/README.md) · [Compare the 141 recipes from this round](current.md) · [Download the rankings](ranking.csv) · [Play the saved examples](https://nanoodle.com/examples/library/play/)

Two new reviewers scored each revision. The median editorial score for the 13 rose from 12 to 32.5 out of 40. [Tap a Morse riddle](https://nanoodle.com/examples/library/play/morse-check/) rose from 8 to 38.5. The table below measures how each workflow performed on its own task.

## What worked on a new input?

Ranks refer to the original recipes, weakest first. Follow a title for examples, instructions and scoring details. The last column gives the reported price for **one selected example** in US dollars, rounded here. The same graph can cost more on another input.

| Rank | Try it | What changed on the same task | Fresh test and limits | USD |
| ---: | --- | --- | --- | ---: |
| 5 | [Find a shelf label mix-up](../../barcode-check/README.md) | A shorter Tencent HY 4.1 Flash prompt took complete rows from 2/4 to 4/4. | 6/6 new rows. The model reads printed numbers and any scans you provide. It cannot certify the bars from a photo. | 0.000276 |
| 6 | [Tap a Morse riddle](../../morse-check/README.md) | Mistral 5 Flash and Nano both sent 11/11 letters. Flash gave the more specific clue. A stricter Nano brief returned no riddle. | Backpack gave 8/8 letters and all 91 beats. A partner still has to judge the clue. | 0.000218 |
| 15 | [Load the midnight ferry](../../float-check/README.md) | Both prompts calculated all ten crossings. Asking Mistral 5 Flash to mention a crate and the outcome improved those endings from 6/10 to 10/10. | 10/10 on a route with two solutions. The endings can sound alike. Your ticket stays local. | 0.000257 |
| 16 | [Guess the object](../../lens-check/README.md) | Both readers immediately recognized the first sneaker. Asking Muse Image 2 for an embroidered patch reduced that to 0/2, then both solved the hint. | The hat and backpack each got one wrong first guess and one blank. All four hints worked. The two blanks leave the difficulty uncertain. | 0.010000 |
| 18 | [Race a knight through the night](../../knight-check/README.md) | Nano miscounted jumps on the second board. Mistral 5 Flash passed 12/12 checks on the same two courses, up from 10/12. | 6/6 on Lantern Hill. Play through the miscount and check the path yourself. | 0.000326 |
| 22 | [Catch a train](../../clock-check/README.md) | Direct and hand-tracing instructions both read two clocks correctly. The direct Mistral 5 Flash run cost 27% less. | Four new faces, zero minutes of reading error. The examples use clean illustrated dials. | 0.000282 |
| 24 | [Plan a paper scene](../../scale-check/README.md) | Tencent planned the cuts. Mean height error in the Muse Image 2 illustration fell from 16.7 to 7.5 percentage points by hand measurement. | 13/13 new measurements. The cinema needed 6 mm more width. Use the scale guides for cutting. | 0.010237 |
| 25 | [Follow a moving subject](../../reframe-the-clip/README.md) | A fixed crop kept the car in 29/97 frames. GLM 5.3 Flash reached 74, then 97. Reversing priority failed 0/97 until we spelled out the coordinate conversion. | 97/97 on each of four final tests, including new balloons. The model missed two chances to fit both subjects. Use the player to adjust the plan. | 0.000579 |
| 26 | [Hide an initial in the stars](../../constellation-check/README.md) | Recraft passed 0/2 puzzles. Muse Image 2 rose from 1/2 to 2/2 when given the high and low points. | Two fresh skies passed by eye. A brightness counter also counted the lighthouse. A shape check fixed that and passed on a snowy scene. | 0.010000 |
| 27 | [Pull focus between characters](../../focus-check/README.md) | Starting both Muse Image 2 edits from one detailed image raised the sharp-to-soft detail ratios from 1.39× each to 2.85× and 4.03×. | Mouse and owl measured 6.34× and 9.74×. One earlier resize scored higher but showed blocks and a seam. | 0.030000 |
| 29 | [Beat the tide](../../contour-check/README.md) | Mistral 5 Flash already chose both best routes. Asking why order mattered took correct explanations from 0/2 to 2/2. | 5/5 best routes across two original maps, a tide change and two new maps. One explanation blurred the flooding threshold. | 0.000293 |
| 32 | [Turn timed lines into subtitles](../../caption-the-clip/README.md) | All three runs preserved seven cues. Phrase guidance kept “the museum of lost umbrellas” together in the Mistral 5 Flash version. | 7/7 fresh cues and a separate 5 ms overlap caught. You provide the times. Check against the recording. | 0.000344 |
| 118 | [Make three ads from one photo](../../one-photo-whole-campaign/README.md) | Raising the tea tin above the fruit took Muse Image 2 from 27/30 to 30/30. Portrait punctuation contrast rose from 1.04 to 7.04. | 30/30 on soap. An extra diamond and a lost side seam fell outside the ten checks. | 0.030000 |

## How to read the evidence

Each comparison starts with the revised task. The historic recipe may do something quite different. A barcode illustration, for example, cannot be scored against a tool that checks real label text. We tried small changes, kept the most useful version and tested it again. Exact answers take priority where they exist. Where a number can reward a bad result, such as a conspicuous seam, we also inspected the output. A few runs cannot establish general reliability. The ranks describe the original versions only.

The [trial ledger](trials.tsv) covers 81 metered trials and 130 model calls, including separate readers, unsuccessful replies and the campaign also counted in the gallery. Together they cost **$0.420180622**. A completed call can still give an empty or wrong answer. Free local comparisons appear on the individual pages. Use [the offline checker](recheck.py) to compare the ledger to the saved results.

```sh
python3 evidence/2026-12-26/second-pass/recheck.py
```

[First twelve comparisons](../README.md) · [Original scores in CSV](../ranking/ranking.csv) · [Current library](../../../README.md)
