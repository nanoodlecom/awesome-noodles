# Join two shots in order

Cut from one camera angle to another while keeping the sound from each shot.

[Open in Nanoodle](https://nanoodle.com/#library=join-two-shots) · [Graph JSON](../graphs/join-two-shots.noodle-graph.json) · [Portable link](https://nanoodle.com/#g=H4sIAAAAAAAAA5WSP4_bMAzFvwrB2XdInKTIaWyBDrdegQ69DqrFREJk0pCYfwj83QvZuThBO7STAOq9n8gnXvCAZl4hi6OM5scFg0ODWW1SrFDPHaHBRtqWuBTYtqXwVu7BUyKscBMouozmgo1ESWjwTDHKsfjppGjwVQKDHgWyF80QGCQ5Su_8zl_2CpskLQgTNLalZMHyNhKogGVRTwmOPkSCHVEXeAvqCbLs2Y1Gso0fwM-FN3Z2DOrha0hZxxv4brXxg1OT5Rw0CINlBzFkJQb1SfbbUZGpEXZX4zdPsBlATQwdZNI8iDbJtgTZ246esa_whGY5q_CM5mVW4RHNop711TVOtTua0jzsuyjW3SfX35KdmsYRWq8H6qeRWq-XN2pj26fmH7Fv00yP3OXLX8DS_gpMD_9_LZzQrBf14KyXqw_n7ZnPouNf5Ie9cOT2HZqNjZn6_meFMfDubt3ifFH0SdqiLrs4hdZJKit0CI6kBK1yp5kam2Rz7G-TxPnqT_BHbv9NrvHavEOzqJDLuep_A1VDjCVDAwAA)

## Try it in the editor

1. Choose **Use sample** to fill the empty inputs.
2. Choose **Run** and keep the tab visible. These steps run on this device without a model or API key.
3. Watch the transition and listen through the second shot. The first clip sets the frame shape.

**With the sample** The toy train crosses the kitchen table. Around 5 seconds, the view drops to track level. Listen for the wheels in both shots. [Watch the cut at five seconds](https://nanoodle.com/guide/local-edits#join-two-shots).

**With your own files** Find **First shot** on the canvas or use the magnifier beside its name in **Outline**. Add two short clips in the order you want them to play. Leave “trim duplicate seam frame” off for separate takes.

## Inputs

Use your own files or save the examples in the table. They come from the [original run](https://nanoodle.com/guide/field-notes/#second-angle). Save each file under its linked name in the repository root for the commands below.

| Input | Saved file | Command-line key |
| --- | --- | --- |
| First shot | [cam-a-take-grok.mp4](https://media.nanoodle.com/subnano/2026-10-28-new-angle-same-take/cam-a-take-grok.mp4) | `take.video` |
| Second shot | [cam-c-h3lite.mp4](https://media.nanoodle.com/subnano/2026-10-28-new-angle-same-take/cam-c-h3lite.mp4) | `cam-c.video` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 3 steps. The next table lists the same connections.](maps/join-two-shots.svg)

</details>

<details>
<summary>How the 3 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. First shot | Supply a video | — |
| 2. Second shot | Supply a video | — |
| 3. Both shots | Join clips | First shot<br>Second shot |

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/join-two-shots.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/join-two-shots.noodle-graph.json
```

Install FFmpeg with ffprobe. You can run this edit offline without a key.

Use the paths to your files after `@`.

Run **one** command and look in `./out` for the results.

**JavaScript**

```sh
npx nanoodle run graphs/join-two-shots.noodle-graph.json \
  --input take.video=@cam-a-take-grok.mp4 \
  --input cam-c.video=@cam-c-h3lite.mp4 \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/join-two-shots.noodle-graph.json \
  --input take.video=@cam-a-take-grok.mp4 \
  --input cam-c.video=@cam-c-h3lite.mp4 \
  --out ./out
```

## Try one change

Use the sample files. Replace `--out ./out` in the same command with `--set combine.dedup=true --out ./second`.

The second shot loses its first frame. At 24 frames per second, the video is about 0.04 seconds shorter. Keep this option off for different camera angles.

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
