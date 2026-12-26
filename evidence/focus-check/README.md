# Who’s watching the crab?

[Open the recipe](../../recipes/focus-check.md) · [Get the graph](../../graphs/focus-check.noodle-graph.json)

Look at the holes in the brass key, then follow the crab’s gaze. Can you trace the tiny curls above the octopus’s eyes before you reach the second frame?

![Sharp red windup crab looking toward a soft turquoise octopus](tide-near.webp)
![The pattern on the octopus comes into focus while the crab softens](tide-far.webp)

A rack focus shifts attention between two distances without moving the camera. **Focus pair** puts the beginning and end of that move in one PNG for a storyboard. **Near focus** and **Far focus** each start from [the same detailed image](tide-scene.webp). You can save the stills separately.

The legs, claws and winding key stayed in place. The bottom picture also gained extra engraving on the octopus’s forehead. The shell below the crab remained fairly sharp after the crab softened. Both images are generated, and the effect can depart from what a lens would produce.

## Try another reveal

In **Scene**, put one character nearby on the left and another watching from farther back on the right. Give each a detail you want to reveal. Leave a gap so the characters do not overlap. Use the [recipe commands](../../recipes/focus-check.md#use-the-terminal) to save the scene, the two stills and the pair.

Replace **Scene** with the text below. This was the first test on a different set, with all camera and focus directions unchanged.

```text
A tiny knitting basket turned into a midnight forest. Near left, a golden yellow knitted mouse with a long curled tail and a black bead nose. Far right, a much larger violet crocheted owl with ivory eye rings watches it from a twig. Soft white moonlight catches the loose fibers. Dark moss underfoot and black felt behind them.
```

![Yellow knitted mouse and a blurred purple owl](forest-near.webp)
![The owl’s cream eye rings and stitches come into focus behind the mouse](forest-far.webp)

The mouse’s whiskers and the loops around the owl’s eyes came into focus in turn. Both kept their poses. Compare the twig and the mouse’s tail with [the original scene](forest-scene.webp).

## How the shot changed

Each gain compares the same region when sharp and soft. Larger numbers mean more detail appeared in the sharp frame. The table uses the original files. The shift is the greater of the two movements we measured using the characters’ colors.

| Trial | Left gain | Right gain | Largest shift | Result | Cost |
| --- | ---: | ---: | ---: | --- | ---: |
| [Short instruction](simple.webp) | 1.39× | 1.39× | 0.27% | Weak change | $0.02 |
| [Explicit blur](stronger.webp) | 1.74× | 1.19× | 0.44% | Octopus stayed soft | $0.01 |
| [Local resize to 48 pixels wide](local-48.webp) | 27.02× | 8.47× | 1.53% | Large blocks and a seam | $0 |
| [Local resize to 120 pixels wide](local-120.webp) | 6.16× | 3.14× | 0.62% | Smaller blocks, visible seam | $0 |
| Shared original, tide pool | 2.85× | 4.03× | 0.62% | Passed | $0.03 |
| Shared original, forest | 6.34× | 9.74× | 0.68% | Passed | $0.03 |

Both early edits started from [this exact frame](start.webp). The short instruction asked to shift focus to the distant character while keeping the shot the same. With stronger directions to soften the crab and sharpen the octopus, the key blurred more, yet the curls stayed soft.

Two local tests reused that same first frame. We split it in half, reduced one side to 48 × 54 or 120 × 135 pixels, then enlarged it alongside its untouched neighbor. Switching sides raised both ratios by erasing texture. Look at the water down the middle. The abrupt join spoils the shot.

For the final version we kept the tide pool description and changed the starting image. We asked for crisp detail on both characters, then used that image twice. Each edit only had to soften one side. We changed both the staging instructions and the editing process, so these trials cannot tell us how much each change contributed.

All paid steps used `meta/muse-image-2` at 16:9 on 26 December 2026. The runner reported $0.01 per image and $0.03 per complete pair. Nanoodle stacked the two stills locally. The full experiment cost $0.09. Another generation can give different results.

## Measure a focus change

We set these checks before opening the first pair. Both subjects should look sharper in the intended frame, the viewer’s eye should switch sides, and neither character should move. We checked poses and props by eye too.

1. Reduce each picture to 640 × 360. Use two fixed rectangles. The left covers 5–45% of the width and the right covers 55–95%. Both extend from 25% to 80% of the height. Keep these boxes fixed even if the scene shifts.
2. Turn each picture gray. Blur a copy by one pixel and average the absolute brightness differences between the two versions inside each rectangle. Fine edges increase this number.
3. Divide the top left score by the bottom left score. Then divide the bottom right by the top right. Both ratios should reach 2. Within each frame, the sharp side should score at least 1.5 times the soft side.
4. Track each character by averaging the positions of pixels close to its color in its own half. Each center should move at most 3% of the frame diagonal. The script reports a missing center if fewer than 0.5% of the frame’s pixels qualify.

For the tide pool the hue windows are red within 24° of 0° and turquoise within 34° of 180°. For the knitted characters they are yellow within 23° of 49° and violet within 39° of 280°. The script requires saturation of at least 90 and brightness of at least 65 on Pillow’s 0–255 scale.

The boxes include parts of the set. Reflections on water and sharp rocks count toward the score. A colored reflection can also pull the estimated center away from a toy. Check the pictures for missing parts, shifts in pose and changes to fine details. Try different hue windows for other characters.

### Repeat the measurements

From this directory with Python 3.11 or later and Pillow installed, run

```sh
python measure.py tide start.webp simple.webp
python measure.py tide start.webp stronger.webp
python measure.py tide local-48.webp --gap 6
python measure.py tide local-120.webp --gap 6
python measure.py tide tide-near.webp tide-far.webp
python measure.py forest forest-near.webp forest-far.webp
```

[Inputs, scores and notes](scores.json) include the original scores and the results from the smaller files here. The `passed` field covers the numerical checks. The `selected` field also accounts for what we saw. The separate stills are 1,152 pixels wide here. The local comparisons are 768 pixels wide and have a six-pixel divider. Resizing and WebP compression can change fine edges.

To check a full-size pair saved by either recipe command, run `python measure.py tide ../../out/Focus_pair.png` here. Use `forest` for the mouse and owl. The default divider is 12 pixels.
