# One photo, three sizes

Use [the recipe](../../recipes/one-photo-whole-campaign.md) with the [tea tin](yuzu-tea.png) and its default copy. Look for “STEEP THE SUN.” and “20% OFF” on each ad. Change **Set design**, **Props** and **Ad copy** once to update the square post, wide banner and portrait poster together. Each edit sees the original photo.

The tea tin and the [soap carton](rose-soap.png) are original mockups drawn locally with shapes, gradients and type. The ads are direct outputs from Muse Image 2. No lettering or retouching was added afterward.

![Tea tin above paper waves in a wide banner](tea-plinth-banner.webp)

| Square post | Portrait poster |
| --- | --- |
| ![Tea tin above paper waves in a square post](tea-plinth-post.webp) | ![Tea tin above paper waves in a portrait poster](tea-plinth-poster.webp) |

## Try another product

Upload [the soap carton](rose-soap.png). Keep the layout steps unchanged. Try these inputs from the separate test.

**Set design**

```text
Create a tabletop of rippling deep red satin against a pale blush pink sky. Raking side light catches the folds and throws soft shadows. Glossy commercial still life.
```

**Props**

```text
Scatter velvety pink rose petals and sparkling round water drops across the fabric at the base.
```

**Ad copy**

```text
PETAL POWER!
2 FOR $9
```

![Soap carton on satin in a wide banner](soap-fresh-banner.webp)

| Square post | Portrait poster |
| --- | --- |
| ![Soap carton on satin in a square post](soap-fresh-post.webp) | ![Soap carton on satin in a portrait poster](soap-fresh-poster.webp) |

## What changed on 26 December 2026

The previous candle workflow made three consecutive edits to one poster. Its headline picked up a stray opening quote that a written review missed. The comparison below starts over with the tea tin, using the same three sizes, set, props, headline and offer in every round. We inspected the pixels ourselves.

**Plain brief.** All three tins kept the label and the three waves. The poster gave its period almost the same brightness as the sky. Fruit partly hid the base in every layout.

**One ink.** We changed the shared instruction about preserving the package and setting the copy. With contrasting ink down to the punctuation, the weakest dot contrast rose from 1.04 to 4.99. The post lost a little contrast. The instruction to keep props beside the package still left the lower rim partly covered in all three.

**Raised stand.** We kept the ink instruction and changed just the placement directions. Lifting the tin onto an ivory stand left its lower rim fully visible in all three images. The stand turned out round in the square post and square in the other two ads. The copy and three waves on the label stayed legible even though the tin took up less of each picture.

| Contrast of the headline period | Square post | Wide banner | Poster |
| --- | ---: | ---: | ---: |
| Plain brief | 5.90 | 1.74 | 1.04 |
| One ink | 4.99 | 5.87 | 8.27 |
| Raised stand | 4.04 | 6.42 | 7.04 |

| Trial | Square post | Wide banner | Poster | Clear package edges | Total | USD |
| --- | --- | --- | --- | ---: | ---: | ---: |
| Plain brief | [9/10](tea-plain-post.webp) | [9/10](tea-plain-banner.webp) | [9/10](tea-plain-poster.webp) | 0/3 | 27/30 | 0.03 |
| One ink | [9/10](tea-ink-post.webp) | [9/10](tea-ink-banner.webp) | [9/10](tea-ink-poster.webp) | 0/3 | 27/30 | 0.03 |
| Raised stand | [10/10](tea-plinth-post.webp) | [10/10](tea-plinth-banner.webp) | [10/10](tea-plinth-poster.webp) | 3/3 | 30/30 | 0.03 |
| Soap test | [10/10](soap-fresh-post.webp) | [10/10](soap-fresh-banner.webp) | [10/10](soap-fresh-poster.webp) | 3/3 | 30/30 | 0.03 |

The soap carton was a fresh test with all four inputs changed. We kept the raised stand and the rest of the graph. All three ads kept the exclamation point, dollar sign, seven petals and border around the label. The poster lost the fine flap seam on the right side of the box. The banner added a tiny diamond on a divider under the price. Neither detail changes the text or the scored outline. Check both if the artwork must match exactly.

Each row is one run. All twelve edits completed at $0.01 each, or $0.12 in total as reported by the runner. The graph uses `meta/muse-image-2` with one original image and one result per edit. We requested 1 by 1, 16 by 9 and 2 by 3. That yielded 1552 × 1552, 2064 × 1168 and 1264 × 1904 pixels. The two sample products have large, short labels. Results on small print or longer headlines may differ.

<details>
<summary>Repeat the comparison with the same layout instructions</summary>

The photo, placement of the text and inputs for each size stay fixed. In each layout step, keep the line break before and after the separator and replace the instruction beginning after the layout description with the text below.

**Plain brief**

```text
Keep the product and its label exactly the same as @Image1. Add large elegant bold poster text as written here, with a smaller offer beneath.
```

**One ink**

```text
Use the entire original package from @Image1 once. Preserve its exact shape, colors, logo details and every letter of the label. Show its whole outline from top to base. Keep the props beside the product without covering it. Set a bold, beautifully kerned headline and a smaller offer in a single contrasting ink, right down to every punctuation mark. Copy these two lines literally, including punctuation. No quotation marks, extra words or added marks.
```

**Raised stand**

```text
Use the entire original package from @Image1 once. Preserve its exact shape, colors, logo details and every letter of the label. Show its whole outline from top to base. Raise the product alone on a tall ivory display plinth. The props rest far below on the floor around the foot of the plinth. Leave the top of the plinth entirely empty except for the product. Set a bold, beautifully kerned headline and a smaller offer in a single contrasting ink, right down to every punctuation mark. Copy these two lines literally, including punctuation. No quotation marks, extra words or added marks.
```

</details>

## How to check the result

Open the images full size and compare them with the product. Then read the title, offer and label on a screen 360 pixels wide.

Each picture gets one point for each check.

1. The headline matches, including case and punctuation. A line break may replace a space.
2. The offer is exact and follows the headline.
3. The ad has no extra words or stray marks such as opening quotes.
4. The two product words match in order.
5. One entire package is visible, with its original shape and the lid or border intact. Even a prop covering one corner loses this point.
6. The emblem keeps its shapes and colors. Count the three cream waves beneath the half sun or the seven coral petals around the plum ring and yellow center.
7. The aspect ratio is within 1% of the request. The image model rounds sizes.
8. The square centers the product under the headline. The poster carries its headline above the product. The banner keeps the headline left and the product right. All copy stays in frame.
9. The tea scene shows teal paper waves, golden sky, cut citrus and green leaves. The soap scene has red or pink fabric, rose petals and water drops.
10. The headline, offer and product name are readable at 360 pixels wide.

The target was at least 29 of 30 points, with only a missed set detail allowed. For close results we prioritized correct copy and logos, layout, then legibility and contrast at phone size. We checked the images by hand against the original mockups and the requested copy. Read every line again before publishing a new campaign.

### Repeat the scoring offline

From the repository root with Python 3 and Pillow installed, run

```sh
python evidence/one-photo-whole-campaign/score.py
```

[The scorer](score.py) checks the saved file hashes, dimensions, transcription and point totals against [the recorded observations](scores.json). Read the images yourself to verify the human judgments.

After seeing the orange period, we also measured its contrast in the original pixels. The recorded coordinates give the center and radius of the final punctuation dot. The script compares the median relative luminance inside half its radius with a ring 1.25 to 1.6 radii away. It divides the lighter value plus 0.05 by the darker value plus 0.05. A ratio close to 1 means the colors have nearly the same brightness. This local measurement only describes the dot, and adds no points.
