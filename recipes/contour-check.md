# Beat the tide to two chests

Raid one island now and another as the tide rises. Can you match or beat the rival captain’s haul?

[Try without a key](https://nanoodle.com/examples/library/play/contour-check/) · [Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA4VW24rcRhD9laKfZWWvjhkIYW1sbEhM2DjES5yHGqkkFdvqUrpaM6vYC_6NQPJz_pJQ3TM749iQp-mRuq7n1Cm9dxu3Oq1ckJbUrX5777h1K9ecusqlZSI7yzhSSK5yAUd78HPCmGCgSK5yd251cXlaucWtzk4qt3Wr88ePK9cx-Vbd6r1LdJfcyj0lTJAGgsQtQRJIW4FmIE36LrwL18gtSCBg9RhaCLIF-8UgaaAIqAfjyEpawzMMsMgMI6ZmAImw3oeIvEEPDU4JOXz6-JfCgLP_3uKU3LecBngTCXWOBCNONTyTORTrRrxEamGNodUKODR-bjn0-eWasBlquAr7RMdZE6wJEnpPEdKA4ZCp2NmSmmOo4aptyyurXDjABv1Mmuv0IrfQSQSEyI1VPCHH2t3fV3tIBozpgMo8ecH2AMpxNQWW8yfHqJw9uTxC5eBWKSUO_cFxxuvglo0Xx_4eX158xeEe5jOrMMD5UeI6xw0tEg8hvB8PEa6PwfqcUOdPzr_GqFFa8m7lRtYU0SN_szs9unzUedTBVU4XTTS6lfvJ4_IlKYADIHTcJJaA3iB5ZCBB2rexx5FquJEZekqAkNsP0oHy3Q57hStIQ5S5H-BFRtGQzcB72pBXiyKxpVjDNWEBf0ebgbgfUsG-F98WQuBoLFToooz59sRNmiPV8BybAQJpohayg8zSY3YqhrYCbFvNc5QzqOHNQLtYcEsL6CDbMkk6jyOn4kbLvTCPa7Ix0jyiA5XMNGGEObQUwci_r4AVOOlDw2r4FRNFaGRD0epa9hel22fgSbVMiESgP2ZrvJSZm2Mkmz9uqYYfslnIdbTxwRGmkoBdqmDDyimP5Vag5a6j7GEHTQ0_4h2P_GcpJEky8IWDAjZRVGEtaQBNMmkNzzmLTMYKtvkSJKbaFMMGqwgDj9hTwTk3iO4SSPCLiZPRBVpMWMOrPkgk4KApzplgRoTcU8pxaniRB31kVStArL2RsMW1J4OpemhdPBKKClD3GtF4wliCrgVjawT7Y-ZYxCVy9rsdxO9R3XHq5IGwFzW86iBI1hkDcxJVXnuqQHEBlRpe04Yi9LwhiIQeAm64RysIsN1wU_pzTXlwciMmb7NljanhKfUcitIiWD6ewLMpfBHITuIInz7-_bYoxg18B68LQp8-_gOz7hW3GUQpgKeUrAyz5pF2WGUwCpszh0NJ14ijg8QESiFRaKgM_ORx6ebPV8NGuCHAtcwJolW8i8wKUeZEuU-LzBE6jronGGxl9i10XiRTtYjHViowWQNOh9SokT1ldhNmr6zJ22EpG8x2SB9xbXY5Sg66YyguNgQV0N3kueHkl2xMn3FW4q3W8IID61Cabjpl_c4tQz8NuKbEDfpiUu2G-b9gfNgP60v4cARIDb8oQcs970Qr0uSxIXhbwU0FL_Oz1yWyOcQm2XiXDVfD1Ua4aFYo5kojl7-17QUaJ4poUudWJ_Vp5Ua8eyO3FNStzs5PTipnMiOBQ_-86yTaqvGydff3v1fOc7g9-nbx9u1ibLddYd81R8tzKqZ5kt195ZIcXTpaVA_3-tOjTebPvvR82J87m7wI_9_1FGWcUikgmPfzM6ukdauLk8ptmLZmPmF461anTyo73ZRlrg363KZv7-__BS_vQd2_CQAA) · [Graph JSON](../graphs/contour-check.noodle-graph.json) · [Samples and scores](../evidence/contour-check/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Treasure map** on the canvas or use the magnifier beside its name in **Outline**. Upload Moth Bay or save a fresh map from Twin Tides. In Tides, change 2 then 3 to 1 then 2. Pick a different island for each stop before running. To follow the worked example, download the [sample image](../evidence/contour-check/moth.png) and keep the supplied text.
2. This workflow has 1 model step. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Count the colored bands, including the beach. An island must be taller than the tide on that turn. Add the two coin values and look for a richer pair.

Use a fictional game map with islands A to F. Pick two rising whole numbers from 0 to 4. An island exactly at the water level floods.

## Check the result

On Moth Bay the 90-coin chest was already underwater at tide 2. The captain still found 111 coins by visiting a smaller chest just before it flooded. [Run notes](../graphs/contour-check.NOTE.txt#L7)

Look at E’s three colored bands. At tide 3 its chest floods. Which other island becomes worth visiting first if the tides drop to 1 then 2?

## Inputs

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Treasure map | [moth.png](../evidence/contour-check/moth.png) | `chart.image` |
| Tides | 2 then 3 | `setting.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 3 steps. The next table lists the same connections.](maps/contour-check.svg)

</details>

<details>
<summary>How the 3 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Treasure map | Supply a picture | — |
| 2. Tides | Supply text | — |
| 3. Rival captain | Write a response | Treasure map<br>Tides |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 3. Rival captain | `mistralai/mistral-5-flash` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_contour.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_contour.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/contour-check.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/contour-check.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves the selected results without repeating the model calls.

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

The commands use the sample from this repository. To try your own file, replace the path after `@`.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named file. Upload Moth Bay or save a fresh map from Twin Tides. In Tides, change 2 then 3 to 1 then 2. Pick a different island for each stop before running.

**Tides** → `input.txt`

~~~text
2 then 3
~~~

Add this option before `--out` in one command below. Keep the file inputs.

`--input setting.text=@input.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/contour-check.noodle-graph.json \
  --input chart.image=@evidence/contour-check/moth.png \
  --save-step surveyor \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/contour-check.noodle-graph.json \
  --input chart.image=@evidence/contour-check/moth.png \
  --save-step surveyor \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths and final text. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 3. Rival captain | Read in the terminal · `step-surveyor.txt` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
