# Two postcards seen sideways

Open a strip on a phone and hold it at arm’s length. Keep the letters upright and turn the screen so one short edge comes toward you. Look down the length of the strip until the red sun looks round. Can you read the postcard?

## Postcard one

[![Long blue and cream strip with a red streak](one-strip.jpg)](one-strip.jpg)

<details>
<summary>Open the square reveal</summary>

![COMET above a mountain observatory](one-reveal.jpg)

</details>

## Postcard two

[![Second stretched postcard with an orange-red sun](two-strip.jpg)](two-strip.jpg)

<details>
<summary>Open the square reveal</summary>

![TIDE above a breaching whale](two-reveal.jpg)

</details>

## Make your own

[Open the recipe](../../recipes/anamorphosis-check.md). Set **Poster word** to three to six capitals and describe a scene in **Illustration**. Keep both inputs filled. Reserve red for the sun. Give your friend just the file from **Wide strip**. The graph also shows the original and its answer.

To make another version of postcard two, use `TIDE` and the following illustration.

> A breaching whale with its tail curling above turquoise waves, leaping fish and a crescent of white sea spray.

If turning the screen is awkward, open the strip in any editor and resize it to a square with the aspect ratio unlocked. That’s what **Square reveal** does to the strip itself. Letters can stay recognizable at full width. Use this as a party trick, never to conceal information.

## What changed on 26 December 2026

The original gallery example asked a model to stretch the letters. The result was an ordinary sign. I tested a new design with a red sun as a guide to the viewing angle. Each trial used one picture from `meta/muse-image-2` and two local resizes, first to 3072 × 256, then to 768 × 768. The Python runner reported $0.010 for each of four generations, $0.040 in total.

| Trial | Files | Letters in the square | Sun on strip | Sun in square | Roundness | OCR on strip / square |
| --- | --- | --- | --- | --- | --- | --- |
| A · Ask for a stretched drawing on a 21:9 canvas | [Strip](wide-strip.jpg) · [Square](wide-reveal.jpg) | COMET 5/5 | 1624 × 45 (36.09:1) | 406 × 134 | 0.330 | Miss / miss |
| B · Draw at normal proportions on a square | [Strip](square-strip.jpg) · [Square](square-reveal.jpg) | COMET 5/5 | 825 × 68 (12.13:1) | 206 × 205 | 0.995 | Miss / miss |
| C · Give the title more space on the square | [Strip](one-strip.jpg) · [Square](one-reveal.jpg) | COMET 5/5 | 705 × 59 (11.95:1) | 176 × 177 | 0.994 | Miss / hit |
| New word and scene with C | [Strip](two-strip.jpg) · [Square](two-reveal.jpg) | TIDE 4/4 | 657 × 54 (12.17:1) | 164 × 164 | 1.000 | Miss / hit |

The first three trials used the same observatory scene. A left a flat oval in the sky. B recovered the sun, but the text reader missed the word. C asked for Helvetica Bold across two thirds of the page with a clear margin and a sun one fifth of the page width. The shooting star stayed below the title, and the text reader picked out COMET. I chose C before trying TIDE and the whale. The new scene delivered two leaping fish and a white arc of spray. The whale’s tail looks more like a flipper.

The target was a sun at least ten times wider than tall in the strip, a roundness of 0.90 or more in the reveal, and all requested letters in order with no extra text. Roundness here means the shorter side of the sun’s bounding box divided by the longer side. This proxy checks proportions. A square would also score 1. I compared each reveal with its requested spelling and saw no extra text.

I used optical character recognition (OCR) to break ties. A hit means the requested word appeared as a separate token. The reader sometimes also detected stray characters in the artwork. Tesseract 5.2 checked the whole image using English and sparse text mode. A miss says nothing about whether a person can still guess the word. With one sample per design and word, these measurements can’t tell us how often a new run will work.

## Check the saved files

With Python and Pillow installed, run the following from this folder.

```sh
python3 check_samples.py
```

Add `--ocr` if Tesseract and its English data are available. The script finds the largest connected vermilion patch and prints the measured dimensions. The JPEGs are the runner’s unedited outputs from the two resize steps.
