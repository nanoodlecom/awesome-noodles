# Rebuild a scene from a photo

Estimate depth in a scene photo and turn the visible surfaces into a 3D mesh.

[Open in Nanoodle](https://nanoodle.com/#library=photo-to-scene-mesh) · [Graph JSON](../graphs/photo-to-scene-mesh.noodle-graph.json) · [Portable link](https://nanoodle.com/#g=H4sIAAAAAAAAA51WUY7bNhC9yoA_aQHZseNtkKqLAEnW2C2a7Bax0yCog4CWxhJrakYdUvYqgYEeoifsSQpSWlubTX_6ZZgYzpt58-ZRX9ROpdNEkclV-jRRNvyeJYo4R6fS37-ocKCykSGP5FWifFtjOOGq6g5uVXo2SVSr0rMnk0TtVToLvxuDNncq_aI83nqVqre4bozNQYPLkBA2whVoqEv2vKIVzZ03lfYIOda-BEPHyBgCmnLwjRD4EmFnnFlbBNfIRmfowFAIgdkFVOjKcUi48Fo87I0vYXHKM4Y3vMOYJNMVigZnctzr1o3hZ3I1Zh4KXTtYY2koB17_gZl3EV5bpiJeNZUuEDAv0I1VojK2LCpVLVrLe3VIFOkq0NTVUKKgOiQ9mU6yE49NbVnn92h8Nh3QeJfn1IAachvrUKlSh1P6RnbYnhACVUw9wtN-Uj3C2QnhAl0mZt0xE3m_B1RxjlalqmAuLD4usDJkRrPxs9HGaleqRP2pUvWBG9DS54h1sHSTjKWPPI9mF1CbGq0hHMNr5i1oD740bjDmvRiPoGHxan49h8W7t7_NP4Q0MQxvdebBlbrGdEUL9N5QkcL5vtQeaqsz7OKMS4AJISA9X9GrOOwUzncG9zUb8hFKuClKKNEUpb8Xf41awDNstKRwHhqqtKF7chiIrxctS46SAKEWdB42RpxPIOyKBoe1Fu0xf76iRX8zhfONZZYE9traBDI01lABLFAIN0FyAWfbQtgMMdreb2opJtu2UCBX6KVN4byw2rkEKiPC4hJwpaE25NuhtIGYQQsgmDE5L03mDRNUOqTysBemIgmXHhETPnq-ol9taH6jM99oG9EdMNl2DNcMOt-ZDBMghkrLNuc9xT9460V3weOBQAvkkzqjrmb5V_Ls9Xk20OfLaB5HcUInyG9JtDKZsOONf1xxgaOZSlQtXNXBhFTShd3UPt6hpvokuDGEwc0-OY-1U-ksUYKObRNo-WRxF_L-eBi00JgcT01YW3UNTCeTvoPpww1736s6CDAM-S6JM58xFuNa57FS6fTJ5PCtxj6PtHlc2Gr0w3h2XDtB7ZgMFfPNhiX0GBwoUZW-XfIWyalU_TCZBJw-fdzSbsU6Kx2UAz5skStN7TrnPFrqUCyYd-59cz3vt3bdwhu-RJiNYRnskerGg3FHC-_MAHjTAfRO3DEyfTIJizZ9NoE9Sx7XKS65DYIVRHAli4ewPoXounTpit5fvVjCh5t3cHmzhH_--ju2EuuMqOHNaQRzuHz9MqBikH9QfzF0_owbm4ND_AmcbqHkfSiEayQwHr7T1Mb7gaGw1hrWwnuHEji5O2SBlxYpR_l-vKLl1Rzev3j9y_Lq7c27y6tY2V7b7UC4dDKWztPu2Hnkjv6hq1BpdDTPYINLbliCU6LOys5serSrm-v5Ygnzi8v5IsLFOQyG1S3qgxczhbXOtuHt69826vkpTZ4jHZ8_X6KcLEMQ9Noh-dC384I-KzFPOmOJXtX5zTC-roVv49OedCGZthjGJGi1N7voHB4q1C6OzBAEN0M3vvOdAIiUoXvoMWVb4xguOKYwtIul9egnaiFndDEk7GIwo4_hW4e2g28cOw1uIlxFX-Acj0913e1V99YeEuV5GHL33N6POlqFffK_0nYm-V85Z9_I-VUd8avrQdbecvqY3hYPh4-HfwFao7ttCQoAAA) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Scene photo** on the canvas or use the magnifier beside its name in **Outline**. Choose a wide picture of one room or street with distinct objects near and far. Avoid faces and addresses.
2. This workflow has 3 model steps. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Move the camera sideways. Inspect gaps behind objects and along the image edges.

## Check the result

In the attic scene, the guide put the telescope, sewing table and lantern in depth order. It flagged the thin tripod legs and lantern glass as uncertain. The file check confirmed a mesh and texture. [Run notes](../graphs/photo-to-scene-mesh.NOTE.txt#L10)

Start from the original viewpoint and move slightly to one side. Look for a thin object that stretches into the wall or leaves a gap behind it.

## Inputs

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Scene photo | Your image, e.g. `scene-photo.jpg` | `src.image` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 4 steps. The next table lists the same connections.](maps/photo-to-scene-mesh.svg)

</details>

<details>
<summary>How the 4 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Scene photo | Supply a picture | — |
| 2. Describe the scene | Read a picture | Scene photo |
| 3. Build the scene model | Build a 3D model | Scene photo |
| 4. Write a viewing guide | Write a response | Describe the scene |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 2. Describe the scene | `google/gemini-3.8-flash` |
| 3. Build the scene model | `microsoft/moge-3` |
| 4. Write a viewing guide | `z-ai/glm-5.3-flash` |

</details>

## Use the terminal

[Install one CLI](README.md) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/photo-to-scene-mesh.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/photo-to-scene-mesh.noodle-graph.json
```

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

Use the paths to your files after `@`.

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/photo-to-scene-mesh.noodle-graph.json --input src.image=@scene-photo.jpg --out ./out
```

**Python**

```sh
nanoodle-py run graphs/photo-to-scene-mesh.noodle-graph.json --input src.image=@scene-photo.jpg --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths and final text. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 3. Build the scene model | 3D file · `Build_the_scene_model` |
| 4. Write a viewing guide | Read in the terminal |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
