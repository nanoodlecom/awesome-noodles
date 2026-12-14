# Repeat a sound under a video

Replace a video’s sound with an audio track that repeats if it ends early.

[Open in Nanoodle](https://nanoodle.com/#library=loop-a-soundtrack) · [Graph JSON](../graphs/loop-a-soundtrack.noodle-graph.json) · [Portable link](https://nanoodle.com/#g=H4sIAAAAAAAAA32SQU7DMBBFrzKatVWVtJWKz4BYFMQGWJh42lh1PJHtNK2qSFyD63ESZCclBSRWkSb_v_n5mTMeUN4IdKwpoHw-o9EoMUTlIwqMp4ZQYsl1TS4NnKrT4CG9h4o8ocCtIasDyjOWbNmjxBNZy13y0zGixA01pCIoCNw6Da3T5EHBwWjiF_fiNtRYVdJl9Pn-EUZpZ2IFyoFqtWGIXpV7iJWK4DMygNmCiUBOByDl7WmWeEO87H1KwBncmRDJwZbT3tKacg_sYaca6CpyECsaF47cGTxWNKSBUHFrNeyJGjAxAHuzM05ZsOR2sZphL_CIcjkXeEJ5OxfYoVwU816MbVrmZirz0DaWlb4urv8uNsfFgVesM3C1ysBivfwGqvrNkCtpgqr_oPfUDV_3C3wz_0OuzXGCZk_ufDCuiyIbi8X6YvwZfKj8smq6i1yAjL6lvn8VaI3bXx2bXSax5zpJ0yFOlTXs0_3k_5BqjnylGbL-lEydr_5Cr2obXfms_gePkiG3RrkQ6NJz1X8Bqga7RzwDAAA)

## Try it in the editor

1. Choose **Use sample** to fill the empty inputs.
2. Choose **Run** and keep the tab visible. These steps run on this device without a model or API key.
3. Listen for a click or gap when the sound repeats. The video should keep its original length.

**With the sample** The rain should last until the window scene ends. The sound repeats just before the end, around 5 seconds. [Hear the two endings](https://nanoodle.com/guide/local-edits#loop-a-soundtrack).

**With your own files** Find **Video** on the canvas or use the magnifier beside its name in **Outline**. Choose a clip and a sound file. Try a sound shorter than the picture to hear the loop.

## Inputs

Use your own files or save the examples in the table. They come from the [original run](https://nanoodle.com/guide/field-notes/#rainy-window). Save each file under its linked name in the repository root for the commands below.

| Input | Saved file | Command-line key |
| --- | --- | --- |
| Video | [2-loop-pixelcut.mp4](https://media.nanoodle.com/subnano/2026-11-07-rain-window-loop/2-loop-pixelcut.mp4) | `loop.video` |
| New sound | [3-rain-sfx-loop.mp3](https://media.nanoodle.com/subnano/2026-11-07-rain-window-loop/3-rain-sfx-loop.mp3) | `ambience.audio` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 3 steps. The next table lists the same connections.](maps/loop-a-soundtrack.svg)

</details>

<details>
<summary>How the 3 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Video | Supply a video | — |
| 2. New sound | Supply audio | — |
| 3. Video with sound | Add a soundtrack | Video<br>New sound |

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/loop-a-soundtrack.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/loop-a-soundtrack.noodle-graph.json
```

Install FFmpeg with ffprobe. You can run this edit offline without a key.

Use the paths to your files after `@`.

Run **one** command and look in `./out` for the results.

**JavaScript**

```sh
npx nanoodle run graphs/loop-a-soundtrack.noodle-graph.json \
  --input loop.video=@2-loop-pixelcut.mp4 \
  --input ambience.audio=@3-rain-sfx-loop.mp3 \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/loop-a-soundtrack.noodle-graph.json \
  --input loop.video=@2-loop-pixelcut.mp4 \
  --input ambience.audio=@3-rain-sfx-loop.mp3 \
  --out ./out
```

## Try one change

Use the sample files. Replace `--out ./out` in the same command with `--set mix.loop=false --out ./second`.

The rain stops at five seconds. Listen for a brief silence before the picture ends.

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
