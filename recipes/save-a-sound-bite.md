# Save a short sound bite

Extract a video’s audio, then save a three-second section as a WAV file.

[Open in Nanoodle](https://nanoodle.com/#library=save-a-sound-bite) · [Graph JSON](../graphs/save-a-sound-bite.noodle-graph.json) · [Portable link](https://nanoodle.com/#g=H4sIAAAAAAAAA3WSz27bMAzGX4XgWQ0Spxky3XpYT7216A7rDqpF18Jk0ZDo_EEQYK-x19uTDLKX2EnbkwSK_H3URx5wg3qhMLClhPrHAZ1FjUlMFFQo-5ZQY8lNQyEHgmly4DG_Q02RUGHlyNuE-oAle46ocU_e8zbX005yutkQGEg1R4HEXbDw6oRewkv4tpNoSgEDG2eJ__7-k8B01rECqSlAGkqljkQ3iUoOFhKV4jiASWDg-90zVM7TLNOGvrZOanjOuOHaK87gwSWhAMKZDP0XwQQLFCxUHKH0rm3JwpajTTN4qgkqF5PASbbmzlt4JXjjQDM8Ktyhvp0r3KP-Ole4Rb0s5kd1MpG7WNLo4qZrPRs7dex4dvS6XRzgxbqnr1Y9vVjfnuk0GDfi_wd68z7WuO-8h9P7DvW6KD6j96Ma2RJdczHpYUE0LlChp_AmNWpc4qj1NB1YdnaQXBSLL9eaPxV6F35N1s9nbBW5yVJ5Naduttwr9-uSBYUnWaMrl2nnj_niPfpd0eDRNfvkyWXS0L5FvVQY8rk6_gM5CYzSVQMAAA)

## Try it in the editor

1. Choose **Use sample** to fill the empty inputs.
2. Choose **Run** and keep the tab visible. These steps run on this device without a model or API key.
3. Listen to the start and end for clipped words. The first second should be gone.

**With the sample** The cut stops mid-sentence. In the last step, set start to 1.6 and length to 4.4 seconds to hear the full line about the train. [Listen to both cuts](https://nanoodle.com/guide/local-edits#save-a-sound-bite).

**With your own files** Find **Video with sound** on the canvas or use the magnifier beside its name in **Outline**. Choose a clip with speech. The last step takes three seconds of audio starting one second in.

## Inputs

Use your own files or save the examples in the table. They come from the [original run](https://nanoodle.com/guide/field-notes/#second-angle). Save each file under its linked name in the repository root for the commands below.

| Input | Saved file | Command-line key |
| --- | --- | --- |
| Video with sound | [video.mp4](https://media.nanoodle.com/subnano/2026-10-28-new-angle-same-take/video.mp4) | `source.video` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 3 steps. The next table lists the same connections.](maps/save-a-sound-bite.svg)

</details>

<details>
<summary>How the 3 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Video with sound | Supply a video | — |
| 2. Full audio | Extract audio | Video with sound |
| 3. Three-second clip | Trim audio | Full audio |

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/save-a-sound-bite.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/save-a-sound-bite.noodle-graph.json
```

Install FFmpeg with ffprobe. You can run this edit offline without a key.

Use the paths to your files after `@`.

Run **one** command and look in `./out` for the results.

**JavaScript**

```sh
npx nanoodle run graphs/save-a-sound-bite.noodle-graph.json --input source.video=@video.mp4 --out ./out
```

**Python**

```sh
nanoodle-py run graphs/save-a-sound-bite.noodle-graph.json --input source.video=@video.mp4 --out ./out
```

## Try one change

Use the sample files. Replace `--out ./out` in the same command with `--set short.start=1.6 --set short.length=4.4 --out ./second`.

The second cut keeps the last words, “kitchen table”, and a short pause. Both files are named `Three-second_clip.wav` after the step.

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
