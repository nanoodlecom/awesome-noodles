# Grow a ceramic tile mural

Choose two motifs and turn a four-letter pattern into a mural of sixteen hand-painted tiles.

[Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA5VVwY7bNhD9lQHPsrL2bjatbrtpkxQpiiLNoUW3h7E4lhhTHIUcWess_O_FUHLtxRpFe5IgkW-Gb957fDI7Uy0LE9hSMtWfT8ZZU5l6aQoj-570nbuOgpjCPJrq5qowe1OtXhdm48jbZKonI_QopjLvI4-AUFPEztUgzhN0Q0T_EB7C25Y5EcjI0LG4TQIMFmSIARA2PMSFJxGK0KM-ArggDDgBAG8guUchCtBisIseXRCyuUYqFf83wSgwOmnhcy6ci5TwI9YtJCILM37NQSL7BBwIvg4YhWIJd9APksC7ppUJFVBAuAdPG8m9rlmEO4i6pIT7aYO01AEHfQJLSxGsw4YD-tIcCjOa6lq5CtgplVOTLUUyh2KmOpGIC82J78zmOdnXF9n--af3Hz7PrVI-ZDvRP0RPFpIn6l1oIA4pkcCGH2ETsSML6z1Y8q5GIeC6jQSecEfKCIwYO3A7jntoPH6jEn64-_TxUplI2IEfAirVLaQhRh6CnfDFhT007C0kwZiRO2dDZtcF6xqe4S-QdDY-U5jkvtHZsZevbw9n1JH9F95ub68u8HZ3_-r-7tJsVCNJBXE2nC9XJ_wv7MIR__Xkgu-fDSZRbyqjYryDvmXhJmLfqnYRkgwh6DieyfelVUp4x0OEyGPSjWoMoK8Der8HpeLY4jSRAugRa_F7WN7OXoB3HqWAJBGV7QWHAvpItUukEHlzMflENTu27Alchw3BxnlVDtmGQHh66ixbght9uYEmOlvCB3TRu0DQoydIokZqIg-iNkouNJ6gji71sGG_FV3kvB-0JXEcoKYgFMmqKrKk8vFzS04SrLHeNllLsHPJrT0Beg84fXKiDQS7WMchtWprF2jkuC1goz2lnuqtHiPrq4A0rJWfIdCOQj5TKuEjUQ_OUhBXoz8Gkto465w3-dAJO4KaPccSfuE5P1xoClhztBSTMst9KiAydwWM2iZH6ClqF-J2VMInQjuhqb4w5QQ8jlffJ9hUQOq9E-UZIXlM7Zxdd8rtmI55mDqtIiMv1vuF7l97rrcTewhTKGha4cm4gGve0fHL9POUHnOZ-_9T5iLQP2UuNlHCrx5rmgY-g2kQ5pHP0TwqPQwdbuml6s78-RAu-Pctd2sVwNnt4nHPg5yHSLbo6urmlCHZiieTZydMLn_z3XzXvXkWIx1b8qYyHQm-6oZEi7xnsZrrmMosK70-dxhdFnzST5c6nt2fjW8OfxXGu7A9u4W9wmwid1pXb-hn10XPUY6xdyiM8NmqnFvzAjSn0_rVJcScov8Vbn0Od_0S7nztRbAj4_OaPnLXizno-YOiXq-UCDvF-M7RqHt7DL-banVT6NsfplpeFSbV6MlUV-Xt4fA3SK3FU8gIAAA) · [Graph JSON](../graphs/rewrite-check.noodle-graph.json) · [Samples and scores](../evidence/rewrite-check/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Tile motifs** on the canvas or use the magnifier beside its name in **Outline**. Pick a motif for LIGHT tiles and another for DARK tiles. Keep the glazes pale and dark. In Seed square, change AB/BA to AB/AA to flip the pattern in the lower left quarter.
2. This workflow has 1 model step. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Each seed letter controls one quarter. A puts light tiles at top left and bottom right. B puts them on the other diagonal.

## Check the result

The AB/BA mural put a fox at each corner and four more in the center. Changing the third letter to A swapped the fox and moth positions in the lower left quarter. [Run notes](../graphs/rewrite-check.NOTE.txt#L10)

Sketch the four quarters of AB/AA. Which quarter has its pale tiles at top right and bottom left? Check your rows against ABBA, BAAB, ABAB, BABA, reading A as light.

## Inputs

An ellipsis marks a shortened sample. In **Outline**, expand the input and choose **Read text** for the full prompt.

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Tile motifs | LIGHT tiles each show a curled sleeping russet fox framed by delicate ochre leaves on warm ivory glaze. DARK… | `setting.text` |
| Seed square | AB/BA | `seed.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 4 steps. The next table lists the same connections.](maps/rewrite-check.svg)

</details>

<details>
<summary>How the 4 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source. **Join text** takes the inputs in the order shown. Its separator can include instructions.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Tile motifs | Supply text | — |
| 2. Seed square | Supply text | — |
| 3. Combine motifs and layout | Join text | Tile motifs<br>Seed square |
| 4. Ceramic mural | Make a picture | Combine motifs and layout |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 4. Ceramic mural | `meta/muse-image-2` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_rewrite.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_rewrite.py
```

</details>

## Use the terminal

[Install one CLI](README.md) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/rewrite-check.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/rewrite-check.noodle-graph.json
```

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named files. Pick a motif for LIGHT tiles and another for DARK tiles. Keep the glazes pale and dark. In Seed square, change AB/BA to AB/AA to flip the pattern in the lower left quarter.

**Tile motifs** → `input.txt`

~~~text
LIGHT tiles each show a curled sleeping russet fox framed by delicate ochre leaves on warm ivory glaze. DARK tiles each show a cream luna moth surrounded by tiny gold stars on midnight indigo glaze.
~~~

**Seed square** → `input2.txt`

~~~text
AB/BA
~~~

Add these options together before `--out` in one command below.

`--input setting.text=@input.txt --input seed.text=@input2.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/rewrite-check.noodle-graph.json --out ./out
```

**Python**

```sh
nanoodle-py run graphs/rewrite-check.noodle-graph.json --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 4. Ceramic mural | Picture · `Ceramic_mural` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
