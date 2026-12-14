# View a photo as 3D points

Turn an object photo into a cloud of colored points you can orbit.

[Open in Nanoodle](https://nanoodle.com/#library=photo-to-3d-splat) · [Graph JSON](../graphs/photo-to-3d-splat.noodle-graph.json) · [Portable link](https://nanoodle.com/#g=H4sIAAAAAAAAA5VW227bRhD9lcG-JAEoRbacIGCCAEms2i7SyIiVBEFVBCNyJG693GV3lpKZwEA_ol_YLylml7rYSYH2keTcZ845_KaMLlV-kimj7TWr_NdvauldrfJvyrqSVK7YFypTjfNB5UrXuCJ1mynxUuZIZSq4Q-PWr6n7zv42-19hj78L2xgM_ynqvfyBbsI-7vh-3FWrS9pbN97VTVC3t79lyorL0yxa9nPRZEoW78IZ51WuOjLGbSSopMnVR00bQGgqFxwgw_gUGqdt4Lmd21nrLaAFt_iditAbaSuWUBjXluCWECNT2btB51ooxMcvdBhKlKuAPsBGhwqmB4GG8N4FDAShouQMjae1ps0Q3lRUXMcPCyyuYek8rLDhIcwqzeCp8cRkAwbtLFTIYB00znQrZ4Fbv8SCeLgbYjHQNpCVbYSukSEWrq7Ti43Kx8ejTN2o_GSUqU7lJ-NRpizWYpdKr8jLpg_HmdaZq12OdBu922Gb-6RtYxyWP8z5bDS6G792JRnZtnMrQ49XVGurB-Phs8HSIFcqU3-oXH12LaBPE0xn5Dxou93nILjB-HQQLxEa3ZDRlobw1rlrwABBZtkv3paw8TqQbHv6-ufJmxlcfXj_cfJZwkVDusEiAFfYUD63qcMcXmyqGImAtV0Z2p6K5gycJZCML-dWriyHF2JXYE0eAaN1XH2sgCu3YdABBB13fH_BQF6j4VilXFvruQ9Wo7ZQ_8jgTohzXZZkgXVJfFizHFcGrS3Jy7fov0QfDaHxboEL04GReRl9TfD3n3-lktEHTl3H2dYtB9B2TTbcyfuTx5U2BCUF1CYVrW0GXGnbZRA8Wm7Qkw3gPCy1pYHAso1wijkQPBXOcvBtEY-9xg5WFGDjnV1l4vbAOksPXs7tpZFpLLEILZpYAoOzphvCOwdYrnVBmQClRn9duo2ND3QTPCbjPWB2lNTf8ylx4fUi7StteH_Wa83a2f6sT_qzftpj6V_OmhvyujS44Me6dEZl6cu0CdFMOA5tQV-4QEMqH2cJcF_6lJ5QfGxbf1lhy6zRssqPnx4fnZyk19ouyVMMEahhlT8Z3WZbsjyEbc_SfaOvW23K_WL3Tcbyxj14T-53-V2beDNz1yRFqSej0bY9lauvA9SPV6YePBmOd1D2hOystqvJcplYPVE0dxyo7nGe4CmlRQWAIEfMlW44USsKdZ_10-jv0tOi1SZhCqbvJj3WFh1clM4ImxJo27SC1wOeT-sXbo9Jerb-FAs4Oh5BcHD0bAQb50sWfojUYDoIlScSJPsg54srj03F-dx-On81g8_TD3A2nUUQ4f1KY67tbeVQtbb0VHJ671pGmx7YLUMP8b3kxCo9CYxFwhDYGV0OBLfarrZd3RWmpCSxQijJ6DX5SD_R_-zt6xR7kFRup0tX2EEjMDOdGMvUeumKbQiiQnyVpKgmrrak4SlStXU7gcrgw0cWBPeYZxkslVLcQ9kPoGEHnkLrrSRatsbA5dvP25HZODKPG3h1efE8PoxPQcR_lyK-jN2kDjJgB3Lr8YPEQhbvgfBEX31MJaylRVptOXw0t-fTTzCbwvRy8g4uZjsePIgMriEbrwFtFz_IW_LS32sTd_M82uwy6-3ukyHDw6u2IX-VBnlpsHuDdo2cQe047A6ml7PgnOFHoJdxr0sKRbVVj5jh1eXFcG5n5xM4n76bXM1gcno2uYqVx9kmtmagNfkuEf5ejEpdxlmIKGXQirQdaOwDhioKyiAKSiRPGf-O2eNOD7i9p3K5gKbx7kaLYj0_0I_KGTlvu5NPWUdUIx0YIglC_O8xGPSa0qJqQhYUDLfML39EQnn8PctXXUNDOHXRMbW-FaWDxqB0xNFETmQvB9tfzp4kJzcRAlC5jVxs3P4hZbL-SpEGt_x1dCzk2zOpMfVdrTgajXoaPRrJX-xa5Ue3_wDc7tAq5QsAAA) · [Saved result](https://nanoodle.com/guide/examples/photo-to-3d-splat) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Object photo** on the canvas or use the magnifier beside its name in **Outline**. Use one sharply focused object. Leave a margin around its outline.
2. This workflow has 3 model steps. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Rotate the point preview. Check the back for gaps. This representation has no polygon surfaces.

## Check the result

The dragon statue produced a GLB with 245,428 colored points. The original photo showed the front, so the backs of the wings and the bottom of the base had to be inferred. [Run notes](../graphs/photo-to-3d-splat.NOTE.txt#L10)

Start at the camera angle of the photo. Orbit past the tip of a wing and watch what happens to the outline as you reach the back.

## Inputs

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Object photo | Your image, e.g. `object-photo.jpg` | `src.image` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 4 steps. The next table lists the same connections.](maps/photo-to-3d-splat.svg)

</details>

<details>
<summary>How the 4 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Object photo | Supply a picture | — |
| 2. Describe the object | Read a picture | Object photo |
| 3. Build the splat | Build a 3D model | Object photo |
| 4. Explain how to view the splat | Write a response | Describe the object |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 2. Describe the object | `google/gemini-3.8-flash` |
| 3. Build the splat | `speridlabs/idol` |
| 4. Explain how to view the splat | `z-ai/glm-5.3-flash` |

</details>

## Use the terminal

[Install one CLI](README.md) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/photo-to-3d-splat.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/photo-to-3d-splat.noodle-graph.json
```

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

Use the paths to your files after `@`.

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/photo-to-3d-splat.noodle-graph.json --input src.image=@object-photo.jpg --out ./out
```

**Python**

```sh
nanoodle-py run graphs/photo-to-3d-splat.noodle-graph.json --input src.image=@object-photo.jpg --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths and final text. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 3. Build the splat | 3D file · `Build_the_splat` |
| 4. Explain how to view the splat | Read in the terminal |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
