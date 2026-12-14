# Score three linked scenes

Join three clips and play one piece of music over the whole sequence.

[Open in Nanoodle](https://nanoodle.com/#library=score-three-scenes) · [Graph JSON](../graphs/score-three-scenes.noodle-graph.json) · [Portable link](https://nanoodle.com/#g=H4sIAAAAAAAAA5WTwW7bMAyGX4Xg2QgSJ00TPcLQYYcN2GHdQZPoWogsepKcNAj87oNsJ3bgomtPAiTy-yny5wWPKFYZOtYUUPy6oNEoMETpI2YYzzWhQMVVRS5dOFmli-_pHUryhBkWhqwOKC6o2LJHgWeylk8pn15jClfsCWLpicAadyANQZGj8Oye3Rc2bnhT1tQBpNNQW3kGdgS1IUXABVRNMAr4SB5iSXAq2RIE-tuQU7RIoL6ok4klfKvJGffSqyzgp4yq7NIK40OEwsuKQBaRPJBUJagmLuDJhEgOCvadsmIXjWu4CRC4cTp6qQ5gXKqtLykB2ZsX46QF2WjDC2wzfEWxWWZ4RrFfZnhCsc6XbTZ0NsoDjY09NrVlqadNbG9NvvsE9tx814EfHjpwvtvcwCfjIvkPor8arVP75uTNUPMULZvYVO6D6CcZ4lvgfT6vOSRfjFz5bslp_j1yl-c9cruZIRVXf4yjO-8OF5PM9Ta_Zt4EfnQW7H1552pNuqlRRN9Qe9Mp0tBHldEhvdAqX237fj6uZ0rdOmg4Gk18p2SZaxSFtIHa9neGaVcmW2m3KdpzlWLTxo5-qtmnReuRbYaRJzFjC8awFY5_sY9z7s1OnybnU_JuTr656dPk9ZS8n5PfynkDfR3dfdBIXi3n6KtTh5xu2f8HHoL6QWoU2wxdOnftP8J-_cB2BQAA)

## Try it in the editor

1. Choose **Use sample** to fill the empty inputs.
2. Choose **Run** and keep the tab visible. These steps run on this device without a model or API key.
3. Watch the first frame after each cut. Listen for one continuous soundtrack in place of the original audio.

**With the sample** The cable car repeats its trip in summer, winter and autumn. The music should play across both cuts for about 15 seconds. [Watch the three trips](https://nanoodle.com/guide/local-edits#score-three-scenes).

**With your own files** Find **Opening scene** on the canvas or use the magnifier beside its name in **Outline**. Add three clips in order, then a music file. Turn off “trim duplicate seam frame” for separate takes.

## Inputs

Use your own files or save the examples in the table. They come from the [original run](https://nanoodle.com/guide/field-notes/#three-seasons). Save each file under its linked name in the repository root for the commands below.

| Input | Saved file | Command-line key |
| --- | --- | --- |
| Opening scene | [take-summer-grok.mp4](https://media.nanoodle.com/subnano/2026-10-26-change-the-weather/take-summer-grok.mp4) | `take.video` |
| Middle scene | [winter-flux.mp4](https://media.nanoodle.com/subnano/2026-10-26-change-the-weather/winter-flux.mp4) | `winter.video` |
| Last scene | [autumn-flux.mp4](https://media.nanoodle.com/subnano/2026-10-26-change-the-weather/autumn-flux.mp4) | `autumn.video` |
| Music | [score-mureka-head20s.mp3](https://media.nanoodle.com/subnano/2026-10-26-change-the-weather/score-mureka-head20s.mp3) | `score.audio` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 6 steps. The next table lists the same connections.](maps/score-three-scenes.svg)

</details>

<details>
<summary>How the 6 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Opening scene | Supply a video | — |
| 2. Middle scene | Supply a video | — |
| 3. Last scene | Supply a video | — |
| 4. Music | Supply audio | — |
| 5. Three scenes | Join clips | Opening scene<br>Middle scene<br>Last scene |
| 6. Scored video | Add a soundtrack | Three scenes<br>Music |

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/score-three-scenes.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/score-three-scenes.noodle-graph.json
```

Install FFmpeg with ffprobe. You can run this edit offline without a key.

Use the paths to your files after `@`.

Run **one** command and look in `./out` for the results.

**JavaScript**

```sh
npx nanoodle run graphs/score-three-scenes.noodle-graph.json \
  --input take.video=@take-summer-grok.mp4 \
  --input winter.video=@winter-flux.mp4 \
  --input autumn.video=@autumn-flux.mp4 \
  --input score.audio=@score-mureka-head20s.mp3 \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/score-three-scenes.noodle-graph.json \
  --input take.video=@take-summer-grok.mp4 \
  --input winter.video=@winter-flux.mp4 \
  --input autumn.video=@autumn-flux.mp4 \
  --input score.audio=@score-mureka-head20s.mp3 \
  --out ./out
```

## Try one change

Use the sample files. Replace `--out ./out` in the same command with `--set combine.dedup=false --out ./second`.

Keeping the first frame after each cut gives you 363 frames instead of 361. Listen for the same piano melody through all three scenes.

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
