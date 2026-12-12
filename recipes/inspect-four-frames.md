# Inspect four moments in a video

Pull stills at 0, 2.5, 5 and 7.5 seconds to compare different parts of a shot.

[Open in Nanoodle](https://nanoodle.com/#library=inspect-four-frames) · [Graph JSON](../graphs/inspect-four-frames.noodle-graph.json) · [Portable link](https://nanoodle.com/#g=H4sIAAAAAAAAA12SzarcMAyFX0WctQlTd0Kn3hYKhS4KhW56u_CNlRt3HCvYnj-GvHtxZsjM7cogS5-OjnTFEeaDQhTHGeb3Fd7BIBebChTKZWIYdDKOHGsg2rEGftZ_GjgxFHrPwWWYKzoJkmBw4RDkVOv5XGDwLeaJu0K9HBKNUlmZfCRLR-9YXuJL_HEIgXLxIWSyhTaKdNMqaslGR5-aljJ3El2mItTJONnE5Hzfc-JYaLKpZJKeLOVBSlOJN40nXwb6Vbs09OVeVwa-Sbn385EkOU4NfRfZUy-J8uH1L3clUxlsoVGOTJKoG2x8Y8qDnZheuZyY49IwN5gVzjDbjcIF5vNG4QTzUW9mdbe02D0_HD0epiDWPbs3r-4ucnHj6d0CbNsFqHfbFdgnO3J-Qq6BM8xO6__qVvrXx-TvlncvN9hC4c1OMNBNCwXn03oS8_xHIfi4fzqWoCsnyVgp9ZAe006S6v6XLVeHijzlrHrfZ906OBitEOu7nf8B23tilqYCAAA)

## Try it in the editor

1. Choose **Use sample** to fill empty inputs, or add your own files. Start with **Video**. Choose a video longer than 7.5 seconds. Change the gap to sample a different interval.
2. Choose **Run** and keep the tab visible. These steps run on this device without a model or API key.
3. Compare the four stills in order. Look for subjects that move or change shape between shots.

## Inputs

Use your own files or save the examples in the table. They come from the [original run](https://nanoodle.com/guide/field-notes/#lighthouse-cat). Save each file under its linked name in the repository root for the commands below.

| Input | Saved file | Command-line key |
| --- | --- | --- |
| Video | [1-pixverse-multi-clip.mp4](https://media.nanoodle.com/subnano/2026-11-06-multi-clip-shot-list/1-pixverse-multi-clip.mp4) | `take.video` |

<details>
<summary>How the 2 steps connect</summary>

Numbers match the editor’s step menu.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Video | Supply a video | — |
| 2. Four stills | Take stills | 1 |

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/inspect-four-frames.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/inspect-four-frames.noodle-graph.json
```

Install FFmpeg with ffprobe. You can run this edit offline without a key. Use the paths to your files after `@`. Run **one** command and look in `./out` for the results.

```sh
npx nanoodle run graphs/inspect-four-frames.noodle-graph.json --input take.video=@1-pixverse-multi-clip.mp4 --out ./out
```

```sh
nanoodle-py run graphs/inspect-four-frames.noodle-graph.json --input take.video=@1-pixverse-multi-clip.mp4 --out ./out
```

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
