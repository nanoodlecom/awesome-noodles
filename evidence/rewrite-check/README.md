# Grow a ceramic tile mural

[Open the recipe](../../recipes/rewrite-check.md) · [Get the graph](../../graphs/rewrite-check.noodle-graph.json) · [See the measurements](trials.csv)

Change one letter and watch the lower left quarter. The four tiles there trade places in the pattern. The other twelve keep their subjects, even as the brushwork changes.

| Woodland · `AB/BA` | Woodland · `AB/AA` |
| --- | --- |
| ![Sleeping foxes fill the four corners and the central square. Cream moths fill the remaining indigo tiles.](woodland.webp) | ![The lower left quarter now begins with a fox and ends with a fox.](quarter.webp) |

## Design a set

Fill **Seed square** with two pairs of letters separated by a slash. Each letter grows into a two-by-two block in the same part of the mural. An A gives you `AB/BA`. A B gives you `BA/AB`. In the finished plan, A means light and B means dark. Every design needs eight of each.

Choose two designs in **Tile motifs**. Use contrasting glazes so you can read the pattern at a glance. Here are two prompts to copy.

| Tide pool · `BB/AB` | Lemon grove · `AA/BA` |
| --- | --- |
| ![Turquoise fish on celadon and pink scallop shells on deep teal.](sea.webp) | ![Yellow lemons on white porcelain and eight-pointed gold stars on cobalt blue.](lemon.webp) |
| LIGHT tiles each show a swimming turquoise fish with cobalt ripples on pale celadon glaze. DARK tiles each show a coral pink scallop shell and tiny pearl bubbles on deep teal glaze. | LIGHT tiles each show a bright yellow lemon with a sprig of olive leaves on white porcelain. DARK tiles each show a golden eight-pointed star and scattered white speckles on deep cobalt blue glaze. |

## Check your pattern offline

Run the first command from the repository root to print a plan without an account. The second reads a picture and requires [Pillow](../../CONTRIBUTING.md#offline-checks).

```sh
python3 evidence/rewrite-check/measure.py BB/AB
python3 evidence/rewrite-check/measure.py BB/AB evidence/rewrite-check/sea.webp
```

The sea mural should read `BABA / ABAB / ABBA / BAAB`. Look for the pair of shells in the middle of row three. Counting eight shells alone could miss a swap.

## Which instruction worked best?

On 26 December 2026 we tested four prompts with the same two woodland seeds and the sea design. We wanted a square with four complete rows and columns, no stray text, all 16 backgrounds correct and at least 15 of 16 subjects in the right places. We inspected every picture. The position counts below held for both the pixel check and our visual count of the motifs.

| What the painter received | Woodland `AB/BA` | Woodland `AB/AA` | Sea `BB/AB` | Correct positions | Total USD |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Rule and seed** | 16 | 16 | 16 | **48/48** | 0.03000000 |
| Four written rows | 16 | 16 | 14 | 46/48 | 0.03016428 |
| Rule and seed, more open glaze | 16 | 16 | 13 | 45/48 | 0.03000000 |
| Four written rows, more open glaze | 16 | 14 | 16 | 46/48 | 0.03019788 |

The open glaze prompt kept motifs in the middle two thirds of each tile. On the first two woodland layouts its smallest brightness margin rose from 1 to 24 levels. It then misplaced three tiles in the lower left quarter of the sea mural. We brought the sea case into the comparison and tested a separate layout step with both glaze instructions. Its six written plans were correct, yet the painter misplaced two tiles in two of the images.

We kept the original rule and seed prompt. A fresh design with lemons and stars then matched **16/16** on both checks. These are single runs per combination. A new rendering can change the subjects, grid or placement.

**How we measured.** [The checker](measure.py) expands the seed independently. It divides the original square image into sixteen cells and reads the median grayscale value in a band around each motif. It ignores the outer eighth on each side and the central half-width square. Light starts at 155 and dark ends at 105 on a scale of 0 to 255. An intermediate value counts as a miss. The margin is the distance from the expected cutoff, negative on a miss. Large motifs can cover the sampled band. Verify the grid and subjects by eye.

**Cost.** The 13 runs cost $0.13036216 in total. Each of the four unmodified 1552 × 1552 WebP images above cost $0.01. The NanoGPT catalog listed `meta/muse-image-2` from 17 December at $0.01 per square image. The six extra layout calls used `mistralai/mistral-5-flash` from 19 December. [The trial log](trials.csv) records exact charges, positions, brightness readings and image hashes. The four selected pictures are included here.
