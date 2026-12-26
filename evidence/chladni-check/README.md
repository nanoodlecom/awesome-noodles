# Sand prints for a record cover

[Open the recipe](../../recipes/chladni-check.md) · [Download the graph](../../graphs/chladni-check.noodle-graph.json)

| Untitled print | Album cover |
| --- | --- |
| ![A rosette with eight pointed gold and turquoise petals](dust-bloom.webp) | ![Dust Bloom cover using the sand print](dust-bloom-cover.webp) |
| ![A coral and ivory rosette](soft-signal.webp) | ![Soft Signal cover](soft-signal-cover.webp) |

**Sand print** makes the first picture. **Album cover** gets that picture plus your title and layout. It can shift the shape or redraw grains as it makes room for the lettering. Keep the first print if you want to typeset it yourself.

The [recipe commands](../../recipes/chladni-check.md#use-the-terminal) save both pictures. To try SOFT SIGNAL, insert both lines before `--out` in the same command.

```sh
--input 'setting.text=An abstract rosette with exactly six round outer petals. Use coral and ivory sand.' \
--input 'title.text=SOFT SIGNAL' \
```

## What changed on 26 December 2026

At thumbnail size, can you still see individual ripples? We wanted at least three distinct ridges on a typical ray from center to rim and a rotation correlation of at least 0.60. We also checked the petals, colors, spelling and resemblance to the original by eye. The first three trials changed only **Sand texture** for DUST BLOOM.

| Trial | Petals | Median ridges | Correlation | Turquoise share | Title |
| --- | ---: | ---: | ---: | ---: | --- |
| [Plain](plain.webp) | 8/8 | 2 | 0.878 | 34.4% | [Exact](plain-cover.webp) |
| [Nested ripples](ripples.webp) | 8/8 | 5 | 0.882 | 5.4% | [Exact](ripples-cover.webp) |
| [Separate colors](dust-bloom.webp) | 8/8 | 4 | 0.827 | 38.3% | [Exact](dust-bloom-cover.webp) |
| [Repeat of separate colors](repeat.webp) | 8/8 | 5 | 0.851 | 37.0% | [Exact](repeat-cover.webp) |
| [SOFT SIGNAL](soft-signal.webp) | 6/6 | 4 | 0.835 | — | [Exact](soft-signal-cover.webp) |

The plain print had fine detail, but its lines merged at small sizes. Asking for nested ripples separated by black channels raised the ridge count. It also mixed the two colors until the turquoise almost disappeared. We kept the third version. Alternating colors on separate lines brought back the turquoise while keeping four distinct ridges. The first two prints scored a little higher on rotation.

We then repeated the default and tried SOFT SIGNAL for the first time. The repeat grew extra curves near the center. SOFT SIGNAL changed the pointed tips to six round loops in coral and ivory. Both covers kept the petal count and spelled the title correctly. This is a small sample. Another draw can differ.

<details>
<summary>Repeat the comparison by changing Sand texture</summary>

Keep the other three inputs at their defaults.

**Plain**

```text
A Chladni sand figure seen from directly above on matte black. Intricate curved lines of fine grains. Center the pattern in a square. No text.
```

**Nested ripples**

```text
Straight overhead macro photograph of a Chladni sand figure on deep matte black. Place the hub at the exact center of the square. One ring of evenly spaced petals in perfect rotational symmetry. Follow the outer silhouette with four nested ripples of sand, each separated by a broad, clean black channel. Let the lines pinch together then bow apart like standing waves. Fine individual glints of mineral dust along the ridges, no solid fills. Leave the tips intact with a narrow black margin. No lettering, borders or other objects.
```

**Separate colors** uses the saved [graph](../../graphs/chladni-check.noodle-graph.json) as is.

</details>

Both steps used `meta/muse-image-2`. The runner reported $0.01 per image, $0.02 per pair and $0.10 for all five runs.

## Check the measurements

Count the outer tips in each pair and check the spelling on the cover. Those are visual checks. The script measures the **unlettered** print alone. From this directory with Python 3.11+ and Pillow installed, try

```sh
python measure.py --gold 8 plain.webp ripples.webp dust-bloom.webp repeat.webp
python measure.py 6 soft-signal.webp
```

The table uses the original 1,552-pixel prints. The unlettered WebP previews here are 768 pixels across. They give the same median counts and rotation scores within 0.001. Resizing can affect color. For instance, turquoise falls to 3.3% in the preview of the nested ripples.

As a cross-check, try `python measure.py 6 dust-bloom.webp`. Testing six petals on the eight-petal preview drops correlation from 0.828 to −0.159. The [offline test](../../test/validate_chladni.py) checks both angles on all five prints.

- **Ridges.** At 256 pixels across, blur by one pixel to soften individual grains. Follow a ray every degree from the center and count dark-to-light crossings of gray level 65. The median across those 360 rays favors distinct lines over a single filled shape.
- **Rotation.** Compare brightness with the same pattern turned one petal, 45° for eight petals or 60° for six. Subtract the mean at each radius first so broad circles and black borders do not count as matching petals. A perfect repeat scores 1. An extra ring of twice as many petals could also score well, so count by eye too.
- **Colors.** After the second trial we added a check for lost turquoise in the default palette. At 256 pixels, count colorful pixels (saturation and value above 80 on an 8-bit scale) in the gold and turquoise hue bands. Divide the turquoise count by their combined total. The bands in Pillow hue units are 10–46 and 109–145. Other palettes need different bands.

These are generated illustrations inspired by Chladni figures. The measurements describe the image. No vibration mode was simulated.
