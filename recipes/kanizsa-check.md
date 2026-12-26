# Make a square appear between stickers

Design four round stickers. A missing quarter of each makes a white square seem to float above the page.

[Try without a key](https://nanoodle.com/examples/library/play/kanizsa-check/) · [Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA41WTY_bNhD9KwMCuSmq7V1vEl2KxSa5NP1AkgItuj2MxZHEmCJVcmSvsvB_L4b0hzZJg54s06M3b97MPPpR7VS1LJTzmqKq_npURqtK1UtVKJ4Gkmff9-RYFcphLwcfGANDR4FUoR5UtVoUalLVerEo1F5VV9eLQjWGrI6qelRMD6wq9TNuCRDiPyMGAhwGwgAb4j2Rg8im3lKI9-7evaZoWgeNHwMEPzp9_rWEW-hNjMa1IDBMAXwDhHUHPW4pAsK-M0ynLJGoB_bQWI8MuPE7Au4IBmyplFy5kr3hDj7kJKBT-hLeeb-FxgdocYjQoW32OAFa71pAazO_aDTFEu78jkJCPlHNmJPEdOi0xKCT7xJhrTA7i_GjOhyKo-6RmI1rL-In9WbKz0lm9a-P8t-8-q78RjvTdgwbO1IBtTAmDcYBGzdBrJE5nbTeiuIYYpGL8I4g9lLygJZgImv9HupAsSbH0HvvwLvcBW3itoSPHQE1DdUMRnrSG2eQx0CQKcTtVKpDoaL5TDOOy-v1RQiLkx_5v3S4G9mPDEMi_YUOq_V3ZLgLhCzS_4TOfI7nefQDmxotGGvHaLwr4XXAPdAD1myn3Oweue5k9p5OpRSPUFtCB4MUmUdwg_W2TZElvLXI0AYcOlOfB-w2BHRtGshe-oAwBKpNJOC9h82UPtpgdAEidGoOcpqy2geXMjeADsYhZFlTKVn-RDi_FiEtHMPqxTNAp-HF1TN5U4D2RnOXDjsSjBLenNoorbu6OUfW6HYoY62phF88iJ4FxA6138cCNj7oxCjMCk9Bo1C6oHYoE5EJo2stgfNcd9BgLdIat8egI7A_fkrqVMZTIkfI_G4a5nhulgzszB4Mx-Nc3loxlrymARMF0i1lHU8rnSBJGEAc25YiA2YDEX5P7CWtR-37wRKTnYD6gSeIA9YExsUk1TvCHV3Qk5lsLLptCe89yyymxRmCcZJIfEZEPPHnMTjACI5IkxZSgxV4KaJH46D3bBpoRmuntMwdwa-_f3zz_jgjWTXkpEABDQZA8bEm-D7LmTaphGzPJ5oWQ0sZO6bRDnaCnYlmY6mE3xJZffLpcNn96htrfb1aXNb60-Ky0p-8cZeVvtU6--Xc217erNNOX63zUq9ePVnqSIOq1L2bGeiAxs1sw_TY0iXJ21MfcwdzkuVqvXiS5Qvr6L0mqyrVE-MP_RjpeUJ9vlK5VlWpZSX35Q6DQTbeRTlSh8PfhbLGbWf3qpU4EV-A5c6dW93gA5-s7lAo9rOgJNwxAGf12tXXgJdL5P8ibuaIV18jzmO_CXaS_RgzBN8PnBVwgrqU_wb2_LQztJe3B3R_qOpqUcjTn6pa3RQq1mhJVYty_fJw-BcY8mrSnwgAAA) · [Graph JSON](../graphs/kanizsa-check.noodle-graph.json) · [Samples and scores](../evidence/kanizsa-check/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Sticker design** on the canvas or use the magnifier beside its name in **Outline**. Try candy orange stickers with small blood orange slices and tiny cream pips. Keep each slice in the outer corner.
2. This workflow has 1 model step. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Look for gaps halfway along all four sides. Cover the stickers with your hands. Can you still see a square?

## Check the result

On the first night print the lower right moon vanished with the cutout. Turning the designs outward kept all four crescents. All four edges still had white gaps. [Run notes](../graphs/kanizsa-check.NOTE.txt#L2)

Find the center of the top edge, between the two disks. Follow it down through the square. Is there any change in the paper color?

## Inputs

An ellipsis marks a shortened sample. In **Outline**, expand the input and choose **Read text** for the full prompt.

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Sticker design | Midnight blue, covered in tiny scattered gold stars, with one small pale yellow crescent moon on each disk.… | `setting.text` |
| Cutout pattern | Create a Kanizsa square optical illusion. Draw exactly four matching round stickers on a clean pure white… | `layout.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 4 steps. The next table lists the same connections.](maps/kanizsa-check.svg)

</details>

<details>
<summary>How the 4 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source. **Join text** takes the inputs in the order shown. Its separator can include instructions.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Sticker design | Supply text | — |
| 2. Cutout pattern | Supply text | — |
| 3. Add your design | Join text | Cutout pattern<br>Sticker design |
| 4. Floating square | Make a picture | Add your design |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 4. Floating square | `meta/muse-image-2` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_kanizsa.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_kanizsa.py
```

</details>

## Use the terminal

[Install one CLI](README.md) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/kanizsa-check.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/kanizsa-check.noodle-graph.json
```

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named file. Try candy orange stickers with small blood orange slices and tiny cream pips. Keep each slice in the outer corner.

**Sticker design** → `input.txt`

~~~text
Midnight blue, covered in tiny scattered gold stars, with one small pale yellow crescent moon on each disk. The effect is a miniature night sky.
~~~

Add this option before `--out` in one command below.

`--input setting.text=@input.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/kanizsa-check.noodle-graph.json --out ./out
```

**Python**

```sh
nanoodle-py run graphs/kanizsa-check.noodle-graph.json --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 4. Floating square | Picture · `Floating_square` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
