# Guess the object from a close-up

Make three picture cards for a friend. Award two points for a correct guess on the first card or one after the hint.

[Try without a key](https://nanoodle.com/examples/library/play/lens-check/) · [Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA51W247cNgz9FUJA37zuXHb24peiSIsWaJsG2QJt0eSBY3NsZmXJlejxToL590KyvfbOXtLkzRfp8JDnkNIntVfZMlHGFuRV9s8nxYXKVL5UiZJDQ-HZ1jUZUYm6U9l6kaiDylZXiepUtg6vOyZdeJV9UkJ3ojL1U0veg1QEdvuBcoGdszUg5Np6Omubd-ad-Q1vCaRyRNBwLq0jyNEVHnbWAcLOMZkihe87dAVIZ6GxbGT8nVvnAnAZI1kTg-3YeYkoYB1YQ4A7IRf_VWwkDXFvBJ1Ax1LBDeWOZOCYwk1lO1jCDyTIOoEV_MxGAE0Ba3hLe0INbMC6glwKr9DAwbZuIAo7NsWMRBFBwvr4rdV6zPI7dUyUwToUtudSkSN1TIbCexJhU07VjzWdl359uX6h9r8bAp-j0xRKYfbooeKyOhPbgDeEt-T67HNHWIPGnHwCnvWeHNQkqIEOpEl8TB2Hda7dbkMpbZCpSedJzKuoEuX5I80ILVeb45ScHDS9kNrlevNCajfURVV9jVqDBEEalLwCa8TGQu_Z81YT-NbtMCewu5kLU_ix3jrLBTnAICSakqDBhhxsLcpoox6TDThkT8W4MHgVixTehJLFhXET3WEu-gAo8VtOJlhuCOz_bdERNJUVWzpsqhQG349hcGtb6bPiO6nGjWNLdFxINViTTcF7LlrU4IUlr8jPdXgT8QryXJonZLieyfBhMWnwwbLpNTgfRNhc9L29utjMRfDUqEy9M68coRDgmJyXtmALjbNFm8ss1z4X9uDZlPp-FmCJbLwAQqORDeR2i1pgq1uCLea3pbNt6PxfiJpYi66y0242sGfqegt7WxP4JuiBcRewpPDaQuc4NFECW4emiE8N2SbAuMC08Sn8EaixB4SP1tZnQYY4TdiUUGJNKbyydWM9jdPLc0GAMRXf2y1qP0ruK9uFUaQP8Z_jvDr1YY1CjlEn4NugvQcWDx3hnpJB0xDdOnBclOSHIjjKbWn4IwZrN-hCa3Z46HlFXC4KTUBcVpOFdg5rSmDbyn1bsIk5zLZUqHcp_Bo2xs_BLMF399D9BhuzA2FzGEabnzl5HPKs9eDnq803J05O4cHIEGh7cX1lZRp-DXI8ZwZvco0l9ea83Gz6CbFa9Oa8fjAhaluQVpkKA-zbuvV0FveerYZOUJlaZuFI26NjFLbGh08PZnFv42DfiZBUsTsGPo4iViS0XK56RsPIWl1dnBJSmQo1UYmKbRwCbtYXKlFVVCq8X69mFF6jc7YDL46biULHBX2Gwvnl4us5XF5czTj8GfQ-YZDr9jkGm8Xii4uwWa7m8cPrFH88f6fo1QNLPBn9i_IP-T6bfn_oT8FdPPc_E_568XL2Mq_-YnX-wAHhfYo_3jTU8X2iNJvb2ZVMB_-GxgzgpgefbguNdTIeqcdEiZ2tivN-WIBqOgf06gnE4Yj-v3jbOd76Md587ZNgY88Paxpn60bmoOePQU_29HPiFHjo3YdrJtjNV8IO_fgc7MVj2CeJnKAOPfYc6uVj1Cd5nKBWT-UzoV59ZQnuu-IE-H2iTEBeroN5w8MqUeG4DnsbNH-pLEysBs3f_ZXP56hJZYv0fHM8_gf5rwtYigwAAA) · [Graph JSON](../graphs/lens-check.noodle-graph.json) · [Samples and scores](../evidence/lens-check/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Secret object** on the canvas or use the magnifier beside its name in **Outline**. Try a golden yellow cable-knit winter hat with a folded ribbed cuff and a fluffy pom-pom.
2. This workflow has 1 model step. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Show 1 Detail, 2 Hint and 3 Reveal in order. Can your friend find the first detail in the full picture?

## Check the result

The first two close-ups gave away the sneaker through its laces. In the third, the boat missed the center. A sliver of orange thread showed up in the corner, then the hint revealed the whole embroidered boat. [Run notes](../graphs/lens-check.NOTE.txt#L4)

Look at the first detail card in the samples. What is the orange thread part of? Name the whole object before you open the hint, then find the same stitches in the reveal.

## Inputs

An ellipsis marks a shortened sample. In **Outline**, expand the input and choose **Read text** for the full prompt.

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Secret object | One scarlet canvas high-top sneaker with cream laces, silver metal eyelets and a cream rubber toe cap. | `setting.text` |
| Patch design | Sew one small teal patch onto the visible surface of the object. Embroider an orange paper boat on the patch… | `style.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 9 steps. The next table lists the same connections.](maps/lens-check.svg)

</details>

<details>
<summary>How the 9 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source. **Join text** takes the inputs in the order shown. Its separator can include instructions.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Secret object | Supply text | — |
| 2. Patch design | Supply text | — |
| 3. Set up the shot | Join text | Secret object<br>Patch design |
| 4. Studio photo | Make a picture | Set up the shot |
| 5. Narrow strip | Resize a picture | Studio photo |
| 6. Wide strip | Resize a picture | Studio photo |
| 7. 3 Reveal | Resize a picture | Studio photo |
| 8. 1 Detail | Resize a picture | Narrow strip |
| 9. 2 Hint | Resize a picture | Wide strip |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 4. Studio photo | `meta/muse-image-2` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_lens.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_lens.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/lens-check.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/lens-check.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves the selected results without repeating the model calls.

The JavaScript runner can need FFmpeg and ffprobe for local image steps. Python uses Pillow. Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named file. Try a golden yellow cable-knit winter hat with a folded ribbed cuff and a fluffy pom-pom.

**Secret object** → `input.txt`

~~~text
One scarlet canvas high-top sneaker with cream laces, silver metal eyelets and a cream rubber toe cap.
~~~

Add this option before `--out` in one command below.

`--input setting.text=@input.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/lens-check.noodle-graph.json \
  --save-step paint --save-step thin \
  --save-step wide \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/lens-check.noodle-graph.json \
  --save-step paint --save-step thin \
  --save-step wide \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 4. Studio photo | Picture · `step-paint` |
| 5. Narrow strip | Picture · `step-thin` |
| 6. Wide strip | Picture · `step-wide` |
| 7. 3 Reveal | Picture · `3_Reveal` |
| 8. 1 Detail | Picture · `1_Detail` |
| 9. 2 Hint | Picture · `2_Hint` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
