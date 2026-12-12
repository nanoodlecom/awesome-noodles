# Score three linked scenes

Join three clips and play one piece of music over the whole sequence.

[Open in Nanoodle](https://nanoodle.com/#library=score-three-scenes) · [Graph JSON](../graphs/score-three-scenes.noodle-graph.json) · [Portable link](https://nanoodle.com/#g=H4sIAAAAAAAAA5WTwW7bMAyGX4Xg2QgSJ00TPcKwYYcV2GHdQZWYWogsepKcNAj87oNsx3bgYmtPBqifH2ny5xVPKFYZOtYUUPy6otEoMETpI2YYLxWhQMVlSS4FnCxT4Ed6h4I8YYYHQ1YHFFdUbNmjwAtZy-eUT28xyRV7glh4IrDGHUlDUOQoPLtn94WN69-UNVUA6TRUVl6AHUFlSBHwAco6GAV8Ig-xIDgXbAkC_anJKVokUNfU2cQCvlfkjHvtqizgp4yqaNMCyQgywgvHAlQdwwKeCurhoeDaalDsonE1gVSeQ0h5ZduUp8pKRS2IvXk1TlqQtTa8wCbDNxSbZYYXFPtlhmcU63zZZP1EozzSONBTXVmWejq8ZhjuXfPYcfNdC354aMH5bjOAz8ZF8h9EfzNap7HNyZu-5yla1rEu3QfRX2WI74H3-bznkPwwcuU_W06r6ZC7PO-Q280Mqbh8MY7uPNsHJpnrbX7LHAo8tdbr_HjnZk26rlBEX1Mz1DmkpY9VAtdORy_VsSu0ylfbbp6P61ml9gw0nIwmvqtkmSsUB2kDNc3vDNONTK7RbpPac5m06VJHP1Xs04F1yCbDyBPNOIJRtsLxX-zjnDvY6dPkfErezcmDmz5NXk_J-zn5vZx30LfV3YtG8mo5R9-c2ue0x_4_cC_qFqlRbDN06btr_gJuPFBsbgUAAA)

## Try it in the editor

1. Choose **Use sample** to fill empty inputs, or add your own files. Start with **Opening scene**. Add three related clips in order, then a music file. Turn off the trim option if the clips have no repeated opening frame.
2. Choose **Run** and keep the tab visible. These steps run on this device without a model or API key.
3. Watch the seat at both cuts. The music should continue across them and replace the original audio.

## Inputs

Use your own files or save the examples in the table. They come from the [original run](https://nanoodle.com/guide/field-notes/#three-seasons). Save each file under its linked name in the repository root for the commands below.

| Input | Saved file | Command-line key |
| --- | --- | --- |
| Opening scene | [take-summer-grok.mp4](https://media.nanoodle.com/subnano/2026-10-26-change-the-weather/take-summer-grok.mp4) | `take.video` |
| Middle scene | [winter-flux.mp4](https://media.nanoodle.com/subnano/2026-10-26-change-the-weather/winter-flux.mp4) | `winter.video` |
| Last scene | [autumn-flux.mp4](https://media.nanoodle.com/subnano/2026-10-26-change-the-weather/autumn-flux.mp4) | `autumn.video` |
| Music | [score-mureka-head20s.mp3](https://media.nanoodle.com/subnano/2026-10-26-change-the-weather/score-mureka-head20s.mp3) | `score.audio` |

<details>
<summary>How the 6 steps connect</summary>

Numbers match the editor’s step menu. Use **Connections** to trace the inputs of a step.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Opening scene | Supply a video | — |
| 2. Middle scene | Supply a video | — |
| 3. Last scene | Supply a video | — |
| 4. Music | Supply audio | — |
| 5. Three scenes | Join clips | 1, 2, 3 |
| 6. Scored video | Add a soundtrack | 5, 4 |

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/score-three-scenes.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/score-three-scenes.noodle-graph.json
```

Install FFmpeg with ffprobe. You can run this edit offline without a key. Use the paths to your files after `@`. Run **one** command and look in `./out` for the results.

```sh
npx nanoodle run graphs/score-three-scenes.noodle-graph.json \
  --input take.video=@take-summer-grok.mp4 \
  --input winter.video=@winter-flux.mp4 \
  --input autumn.video=@autumn-flux.mp4 \
  --input score.audio=@score-mureka-head20s.mp3 \
  --out ./out
```

```sh
nanoodle-py run graphs/score-three-scenes.noodle-graph.json \
  --input take.video=@take-summer-grok.mp4 \
  --input winter.video=@winter-flux.mp4 \
  --input autumn.video=@autumn-flux.mp4 \
  --input score.audio=@score-mureka-head20s.mp3 \
  --out ./out
```

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
