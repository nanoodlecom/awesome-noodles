# Grow a ceramic tile mural

[Open the recipe](../../recipes/rewrite-check.md) · [Get the graph](../../graphs/rewrite-check.noodle-graph.json) · [See the measurements](trials.csv)

Change the third letter of the seed. Foxes and moths trade places in the lower left quarter. The other twelve tiles keep their subjects, even as the brushwork changes.

| Woodland · `AB/BA` | Woodland · `AB/AA` |
| --- | --- |
| ![Sleeping foxes fill the four corners and the central square. Cream moths fill the remaining indigo tiles.](woodland.webp) | ![The lower left quarter now begins with a fox and ends with a fox.](quarter.webp) |

## Design a set

In **Seed square**, separate two pairs of letters with a slash. Each letter controls one quarter. Replace A with `AB/BA` and B with `BA/AB`. Read A as light and B as dark in the finished plan. You’ll need eight of each.

Copy either prompt below into **Tile motifs**, or invent your own pair with contrasting glazes.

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

Asking for open glaze around each subject raised the smallest brightness margin from 1 to 24 levels on the two woodland layouts. That prompt then missed three positions in the sea mural. We added the sea design to the comparison. A separate model wrote six correct plans, yet the painter misplaced two tiles in each of two pictures.

We kept the original rule and seed prompt. A fresh design with lemons and stars then matched **16/16** on both checks. These are single runs per combination. A new rendering can change the subjects, grid or placement.

**How we measured.** [The checker](measure.py) expands the seed independently. It divides the original square image into sixteen cells and reads the median grayscale value in a band around each motif. It ignores the outer eighth on each side and the central half-width square. Light starts at 155 and dark ends at 105 on a scale of 0 to 255. An intermediate value counts as a miss. The margin is the distance from the expected cutoff, negative on a miss. Large motifs can cover the sampled band. Verify the grid and subjects by eye.

The 13 runs cost **$0.13036216**. Each original 1552 × 1552 WebP above cost $0.01. The NanoGPT catalog dated `meta/muse-image-2` to 17 December and the optional planner `mistralai/mistral-5-flash` to 19 December. [The trial log](trials.csv) records exact charges, positions, brightness readings and image hashes.
