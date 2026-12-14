# Make a textured 3D prop

Rebuild a single object from a photo and inspect the textured GLB.

[Open in Nanoodle](https://nanoodle.com/#library=photo-to-game-ready-mesh) · [Graph JSON](../graphs/photo-to-game-ready-mesh.noodle-graph.json) · [Portable link](https://nanoodle.com/#g=H4sIAAAAAAAAA41WbW_bNhD-Kwd-6QbIjlOnQ6YWBZrFSzq0cZE4LYqlKM7iWeJMkRpJ2daKAPsR-4X7JcOR8kvSDtsnW9Lx3vg8z90XsRL5cSa0kiIfZ8Lw77NMGCvJi_zXL2KhSEsv8i-isNo6kYuOtLZrkYlAmyBy8RaXBAj81DqSMD6HxtnmztyZa5q3SktA8MqUmsDOf6MiwMLZGhCaygYLaCQo4xv-ECraO7p4czZkLzcBXYC1ChVM0_l4cAjXNmCgeKi2kvRXruZYLDNojSTnlaT4PVTKAMmS_BBebfNaKVqDJlyR54OeAB2hh9YU5AIqMxT3meDmiGKgTCATuAFdQ_zG1nV6sRb5-OkoExuRn4wy0Yn8hB8N1myX6qjIkbjPDjuraizZYBfDu0Lsjh3WvA_aNtqi_GbM0-PRQ_-xOSIXpbWlpqOSamXUYDw8HSw0-kpk4neRi4-25apj43zrVtRZB8ps72kQ7GB8PqjJV9CohrQyNIQ31i4BudvKH9zn2qnA7Ybp2S-Tn2Zwc3v9fvKRvUVD2mARwFfYUH5nUoE5vFhXmO7tIVqUz8AaAo748s68V7TO4QXbFViTQ8BozS9SBr6yaw8q4ezB2bcYyCnUPmbJiG6d753VqAzU3zJ44OJSSUkGGE_-MOdvYW2BLhoyIeY41x1o7pdWS4K___wrpYwu-IRhbm3d-gDKrMiEB2F_dlgqTSApoNIpZ2Uy8JUyXQbBofENOjIBrIOFMjTYESmFQHBUWOODa4ugLNfaQUkB1s6aMuNjT4w19OTlnXmnuRkLLEKLOqbgwRrdDeHKAsqVKigDY6FGt5R2beIDbYLDZLynS0LSHs3n5Aun5um60gXvQb1SXlnTg_qkB_UPPZP-BdS-Iaekxrk_UtLqoxo3R6F1c-ZKtJk2IR4gg3NNn5u5E3lwLWWJd5_72I5Qc9aNs3UTDtnI97Iv4Cwq2va-9rnHWOMtI08fJf9V9riZ2SUZL3LxbDTa5ipy8ccA1VGp68Gz4XjHTxYja5QpJ4uFdZxdkmDf-UB1T95EOs6sbBl0gaHpK9X4JJ4HGh2cSqSJmHNRpntZnl5NehrNO3gtrYa3uIEZd3QIs4pAmaZlUjK9e4amSwa7SDF7ef4Q8zl-OoJg4fh0BGvrpGcRiPzXHYTKETFdXWCQYumwqXx-Zz5cvprBx-ktXExnkSkMXtTQWN2VDF1OO4bbgiiH8SgbjUa70vqib9_7DCRptSIuHH0k1cWbs_T5YOB4oHpOUpKMEZ-OTk6bDczR0yDpQKS0sa5GDTU2HhrdeqgpoNaqGDjblpUh79PH796dXX8_hBvsoGE2xXL7ycINW2BBHjrbQoEGtCqrkAFJFWKYxikTdhrBVC8B4QJb7xUa8I3GeAfGhiG3a3I9gdczOL-evruB11e7k1yoqhvLAiCVo9h2ZYKFM02sVRncGhU6_okd5uAXVtqQxb9eq4KcB98WFTfvnWs93sSXGZxhPW_hJrRSJdn_qWU1LgpqQoy8sC6tA8oEZcohvA6Azikes61xqixJ5gfz2y4WHKyo0GERyAGbxNIT2hrWrWw7xj0DarnQdje6VWAXwzszu5zA5fRqcjODyfnF5Cb2I4I5SasHWpHrkjjvB4dUfMEhDpAMWh5DB-PwiYcqiv8gin9UuudRantVBh0ri1NuB6uIhiy6jdQkW1NwXczoK8gyq2DeypLCczgQeBbnQ4nvFd0RYNM4u1E8t57vp0hltUxI7xnK4p3Wo-DBF6iJYznSGNSKUno1oWd1GG713xNvOgX5r7W-6hoawrmNB1NPt6PpoGMgLUWMAovnfihEfdpL6mQTGQKVXbNUFBUVy28orNb1w9Hw43bJOh7df-Il1iz7pdXZmlWW19jdOtUk4UzL1jYTfcz-7aHxdmA9tI_y_f_dPn3sti_lv50-Ch-X7J3b8WO320721v3wur__dP8PBjJfA9sLAAA) · [Saved result](https://nanoodle.com/guide/examples/photo-to-game-ready-mesh) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Object photo** on the canvas or use the magnifier beside its name in **Outline**. Pick a clean view of the whole object with a plain background.
2. This workflow has 3 model steps. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Rotate the model and inspect the back, underside and thin edges. A single view leaves these areas uncertain.

## Check the result

The dragon’s wings, coiled body and base survived as textured surfaces. The whiskers and horns were approximate, and the original photo never showed the back of the wings. [Run notes](../graphs/photo-to-game-ready-mesh.NOTE.txt#L12)

Turn the object until a fine detail crosses the outer edge. Does it change the silhouette, or does it disappear as the surface turns away?

## Inputs

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Object photo | Your image, e.g. `object-photo.jpg` | `src.image` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 4 steps. The next table lists the same connections.](maps/photo-to-game-ready-mesh.svg)

</details>

<details>
<summary>How the 4 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Object photo | Supply a picture | — |
| 2. Describe the object | Read a picture | Object photo |
| 3. Build the mesh | Build a 3D model | Object photo |
| 4. Explain how to check the mesh | Write a response | Describe the object |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 2. Describe the object | `google/gemini-3.8-flash` |
| 3. Build the mesh | `speridlabs/idol/max/turbo` |
| 4. Explain how to check the mesh | `z-ai/glm-5.3-flash` |

</details>

## Use the terminal

[Install one CLI](README.md) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/photo-to-game-ready-mesh.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/photo-to-game-ready-mesh.noodle-graph.json
```

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

Use the paths to your files after `@`.

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/photo-to-game-ready-mesh.noodle-graph.json --input src.image=@object-photo.jpg --out ./out
```

**Python**

```sh
nanoodle-py run graphs/photo-to-game-ready-mesh.noodle-graph.json --input src.image=@object-photo.jpg --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths and final text. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 3. Build the mesh | 3D file · `Build_the_mesh` |
| 4. Explain how to check the mesh | Read in the terminal |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
