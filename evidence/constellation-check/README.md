# Hide an initial in the stars

[Open the recipe](../../recipes/constellation-check.md) · [Get the graph](../../graphs/constellation-check.noodle-graph.json)

One island, two letters. Start at the left and connect only the biggest amber stars with your finger.

| Pine island | Back at camp |
| --- | --- |
| ![Five gold lights above the trees and a tent.](island.webp) | ![Five lights at different heights above the lake.](camp.webp) |

<details>
<summary>Read the sky</summary>

On the left, the first star is high and the path dips twice. That makes **W**. On the right, the first star is low and the path rises twice. That makes **M**. Turn either card upside down and try again.

</details>

## Make one for someone

In **Place to remember**, choose a few things a friend would recognize without a place name. For **Secret initial**, use the first letter of a name, a place or an inside joke. W, M and V are good starting points. Leave out full names, addresses and other private details.

Share just the picture. A hint for the back of the card could read “I remember the red canoe. Look above the pines for the first letter of the person I’d take back.”

## From the shore to the snow

| Whale watch | Last ride home |
| --- | --- |
| ![Three bright stars above a striped lighthouse and a whale leaping from the surf.](shore.webp) | ![Five bright stars above a cable car and a chalet in the snow.](snow.webp) |

<details>
<summary>Reveal the letters and copy the scenes</summary>

On the left, **V** dips once. Try this in **Place to remember**.

> A tall red and white striped lighthouse on a cliff, a breaching blue whale, and rolling turquoise waves tipped with foam.

On the right, **M** has two peaks. Try this scene with a different letter.

> A yellow cable car crosses a snowy mountain valley above a red chalet with glowing windows and a winding turquoise stream.

</details>

## Which prompt kept the secret?

On 26 December 2026 we compared two image models with the same square postcard brief, then added a short guide to placing the stars. A successful puzzle needed the right star count and geometry, all three landmarks and no writing or connecting lines that gave away the answer.

| Model and wording | W above the lake | M above the lake | Shapes | Puzzles | Per card |
| --- | --- | --- | ---: | ---: | ---: |
| Recraft V4.1 Flash V2, mark each bend | Faint lines traced the W | Long lines joined the wrong points | 1/2 | 0/2 | $0.007 |
| Muse Image 2, mark each bend | Five separate stars | The center star was missing | 1/2 | 1/2 | $0.010 |
| **Muse Image 2, specify high and low points** | Five separate stars | Five separate stars | **2/2** | **2/2** | **$0.010** |

All six pictures kept the lit tent, red canoe and reflected pines. Compare the [missing star](missing-star.webp) with the second card above. With a guide to spacing and heights, the middle star returned. To try the earlier prompt, open **Compose the postcard** and remove the sentences from “Count every point” through “Keep the two rows well apart.”

## Where the check went wrong

We chose the new prompt before trying the lighthouse and the letter V. The card had the whale, striped tower and foamy waves. The three bright stars traced a V. Our first counter reported **seven** lights. It also found the lantern, two stripes and a lit building.

We kept that result and added a shape check. At least 70% of each bright patch now has to fall in a cross through its center, with each arm a fifth of the patch’s width or height. The same image then yielded three stars. The Recraft M went from ten candidates to three and still failed. A person could see five large stars in that picture, joined by confusing lines.

We kept the revised counter and tried a fresh scene. It found all five stars of the M over the chalet. The yellow cable car, glowing windows and turquoise stream were all there. Both new landscapes passed the puzzle test. We tested only W, M and V, with one image per trial. Other initials may be ambiguous.

The [trial log](trials.json) records both counts, the visual checks and all eight charges, **$0.074** in total. Each call returned one square image. Muse produced 1552 × 1552 pixels and Recraft produced 1024 × 1024.

## Check another postcard offline

Install [Pillow](../../CONTRIBUTING.md#offline-checks). From the repository root, try the following on a saved original, then substitute your own file.

```sh
python3 evidence/constellation-check/measure.py W evidence/constellation-check/island.webp
python3 evidence/constellation-check/measure.py V evidence/constellation-check/shore.webp
```

[The checker](measure.py) looks for separate bright cores in the top two thirds of the card. It filters small sparkles and keeps cores at least one eighth the area of the largest candidate. It expects five stars for W or M and three for V.

The path must span at least 35% of the card’s width and 12% of its height. Consecutive stars must be at least 6% of the width apart. The two rows must be separated by at least a third of the path’s height. The endpoints may differ by up to 35% of that height.

Add `--brightness-only` to the second command to reproduce the seven-light count. Check the picture too. A bright roof or a connecting line can fool the detector. These are imaginary skies for a game.
