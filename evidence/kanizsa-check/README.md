# Can you make the square disappear?

Trace the top of the white square with your finger. What color is the line halfway across? Now look at the same four stickers turned around.

| Original print | Each corner turned 180° in the viewer |
| --- | --- |
| <img width="360" src="night.webp" alt="Four blue stickers with crescent moons and inward cutouts"> | <img width="360" src="turned.png" alt="The same four stickers with the openings facing away from the center"> |

**Try it offline.** Save [turn.html](turn.html), [night.webp](night.webp), [small-orange.webp](small-orange.webp) and [fern.webp](fern.webp) together. Open the HTML file in a browser. Tap a single disk, then try **Turn all outward** and **Restore the print**. **My print** opens a square picture on your device. The viewer turns each sample about its measured disk centers and a new print about the center of each quadrant. It makes no model calls.

**Make another print.** In the [recipe](../../recipes/kanizsa-check.md), change **Sticker design**. Try a small object in the outside corner of each disk. Leave **Cutout pattern** alone for the first run. The [graph](../../graphs/kanizsa-check.noodle-graph.json) combines those two inputs into a single image request.

## Which print worked best?

Each link below opens one original Meta Muse Image 2 result. On 26 December 2026 the Python runner reported $0.01 for each square image, $0.06 total. These are single attempts with different prompts. They show what worked on these prints. A rerun can differ.

| Print | Centered cutouts | Aligned sides with a blank gap | Shortest gap¹ | Center near white | Center pure white |
| --- | ---: | ---: | ---: | ---: | ---: |
| [First sky](first.webp) | 4/4 | 4/4 | 30 px | 100% | 99.99% |
| [Sky with a white overlay](overlay.webp) | 0/4 | 0/4 | 3 px | 96.44% | 0.63% |
| [Sky with moons toward the outside](night.webp) | 4/4 | 4/4 | 28 px | 100% | 99.98% |
| [Blood orange](orange.webp) | 0/4 | 4/4 | 32 px | 96.98% | 95.43% |
| [Small blood orange](small-orange.webp) | 4/4 | 4/4 | 24 px | 100% | 99.98% |
| [Fern](fern.webp) | 4/4 | 4/4 | 27 px | 100% | 91.39% |

I counted three visible moons in the [first layout](first-layout.txt). The lower right moon was missing. Asking for a [white overlay](overlay-layout.txt) still gave three moons and nearly closed the gaps. **Moving the motifs toward the outside** kept all four moons, four centered cutouts and four open gaps. That layout is the default.

As a check, I measured the [turned screenshot](turned.png) too. The shortest gap stayed at 28 px. The count of aligned sides fell from four to zero. The viewer reuses the original print for this comparison.

I then changed only the design. The [first fruit prompt](orange.txt) gave aligned cuts that missed the disk centers. The fruit intruded into the expected square. [Smaller slices with cream pips](small-orange.txt) cleared all four corners. The [fern print](fern.txt) passed the geometry check but has a faint shadow near the cuts. That prompted the extra pure white column. All four sampled gaps on every print except the overlay were pure white.

## Check a print

¹ [measure.py](measure.py) scales a square image to 640 px. It estimates one disk per quadrant from pixels with a color channel below 180. Each disk needs three mostly covered quarters, an empty inward quarter and straight cuts within 5° of horizontal and vertical, within a tenth of the radius of the center. A side needs cuts aligned within 3% of the distance between disk centers and a gap wider than 5 px. The script checks the middle half of each gap in a 20 px strip and the expected square inset by 3%.

At least 99.9% of each sampled region must have red, green and blue values of 235 or more. Pure white means all three are 255. A pass also requires disk diameters from 18% through 45% of the canvas and side lengths within 5% of one another. Pale designs can confuse the disk detector. Only the viewer can say whether the square seems to float.

From the repository root with Python and Pillow, check the saved prints for free.

```sh
python -B evidence/kanizsa-check/measure.py
python -B evidence/kanizsa-check/measure.py evidence/kanizsa-check/turned.png
```

With [nanoodle-py](../../recipes/README.md#current-runners) configured, run the small orange example and check the result. The first command spends model credit.

```sh
nanoodle-py run graphs/kanizsa-check.noodle-graph.json \
  --input setting.text=@evidence/kanizsa-check/small-orange.txt --out ./orange-print
python -B evidence/kanizsa-check/measure.py ./orange-print/Floating_square.webp
```
