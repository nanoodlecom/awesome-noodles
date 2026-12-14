# Inspect four moments in a video

Save pictures at 0, 2.5, 5 and 7.5 seconds to see how a video changes.

[Open in Nanoodle](https://nanoodle.com/#library=inspect-four-frames) · [Graph JSON](../graphs/inspect-four-frames.noodle-graph.json) · [Portable link](https://nanoodle.com/#g=H4sIAAAAAAAAA12ST4vbMBDFv8rwzsKkbkxTXQuFQm8Le9ntQWtN1trIGiMpdkLwdy9yUifbk2D-_PTmzVwwQn9RCGI5Qb9c4Cw0UjYxQyGfB4ZGK33PoQSC6UvgqeSp48hQ2Dv2NkFf0IqXCI0zey9T6edThsavkAZuM-3lGKmXwkrkAhkanWV5Da_hyYxMg2vzMXIik2mjqK4aRQ2ZYOlb1VDiVoJNlIUSM3Uy_QNQ25nwzqlaSIu2yeWOnkuyoh_SDyYy5Y6vElJ23i8KJFqOFf0WOdBeIqXj2we3OVHuTKZeRiaJNzylzgxMb5wn5kCpk5wqzAon6O1G4Qz9faMwQX-tN7O6WZnNge9OjsfBi7GPrs2rq4tcXHn1bgE2zQKsd9sVuI-m5_SAXAMn6F1d_9e30n_eJ_-0tFu7xhYK72aARl01ULAurqcwz38UvAuHhyPxdeFE6QulHNB92kFi2fuynOJQloeaVe_nqusPFrpWCOXdzn8BjfLjX54CAAA)

## Try it in the editor

1. Choose **Use sample** to fill the empty inputs.
2. Choose **Run** and keep the tab visible. These steps run on this device without a model or API key.
3. Compare the four stills in order. Look for subjects that move or change shape between shots.

**With the sample** Look for the dark lighthouse, a breaking wave, a cat at the switch and the bright beam, in that order. [Compare all four pictures](https://nanoodle.com/guide/local-edits#inspect-four-frames).

**With your own files** Find **Video** on the canvas or use the magnifier beside its name in **Outline**. Choose a video longer than 7.5 seconds. To compare closer moments, try a gap of 1 second.

## Inputs

Use your own files or save the examples in the table. They come from the [original run](https://nanoodle.com/guide/field-notes/#lighthouse-cat). Save each file under its linked name in the repository root for the commands below.

| Input | Saved file | Command-line key |
| --- | --- | --- |
| Video | [1-pixverse-multi-clip.mp4](https://media.nanoodle.com/subnano/2026-11-06-multi-clip-shot-list/1-pixverse-multi-clip.mp4) | `take.video` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output. Stills from one step to another share a wire.

![Diagram of 2 steps. The next table lists the same connections.](maps/inspect-four-frames.svg)

</details>

<details>
<summary>How the 2 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Video | Supply a video | — |
| 2. Four stills | Take stills | Video |

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/inspect-four-frames.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/inspect-four-frames.noodle-graph.json
```

Look for `frames.stride` in Settings. If it is missing, [update the runner](README.md#current-runners) before continuing. Older versions save only the first picture.

Install FFmpeg with ffprobe. You can run this edit offline without a key.

Use the paths to your files after `@`.

Run **one** command and look in `./out` for the results.

**JavaScript**

```sh
npx nanoodle run graphs/inspect-four-frames.noodle-graph.json --input take.video=@1-pixverse-multi-clip.mp4 --out ./out
```

**Python**

```sh
nanoodle-py run graphs/inspect-four-frames.noodle-graph.json --input take.video=@1-pixverse-multi-clip.mp4 --out ./out
```

## Try one change

Use the sample files. Replace `--out ./out` in the same command with `--set frames.dir=end --set frames.stride=60 --set frames.startSec=2.5 --set frames.endSec=7.5 --out ./second`.

At 24 frames per second, a stride of 60 gives you a picture every 2.5 seconds. Reading backward in this range gives you three pictures. Look for the beam, the paw and the wave.

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
