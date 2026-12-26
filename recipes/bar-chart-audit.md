# Proofread a bar chart

Compare the title, unit and printed values in your chart with a source table. Get a list of corrections and missing labels.

[Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA4VV227bRhD9lcE-tQDDSvIlCl8K13Fao05bxA7gouzDiByJCy1n2b1YZmz9ezBLKqLQAn0jlrNnZs6cOfuinlQxzxTbmrwq_npRulaFquYqU6HvSL5t2xIHlSnGVg7uA7oADTlSmXpWxdlFpnpVnF9kaqeKs8UsU2tNpvaqeFGBnoMq1B_O2rUjrAFhhQ6qBl0oueRr23boCEJDEHQwlEFkHQC5hs5pDlTDE5pIHjRDb-N4F3Y6NIDgbXQVQcCVoRx-pgAIRvsAdg2VdY6qoC37hNdq7zVvwOCKjM8l_dBLwrpOsLrFDeUwLWv4IQD3Q7LKmtiyz-HO2i2srfuGvEI3pKoaqraA3MM_kbyUAC26rYdVD9RTrvb77MC1wB_pjp2xWB_ZnpQ10H0-P-F7sTzhewgs1CTBymlaHxOkiRyHOeHvFP9yPvuvBONAH2RWBdxjiK7GHqyryfmSP7MOBVSx8yXf-M6R97aAxduS7zAEKuByWfI1dl2sKs22gPOLkj8YDLBrtPw_m4soTA0rR7sCluclf7RVgwXM36l9prz-QpNCFovZlEqqtuSOvRrTHlu9E1lMNDG0u5Q2e1Ush27P3p5029qaTCKNK-LwQ9Of5_M3a4O-kSzUduSEAsGfqUy1-Pxgt8ReFWp-OZMj3_tA7ckOWCbw5DR5kekgmg1q9iEJzseuM5rqg6p_sqEZFJC0lU5B1Bk5uOhlRWoMmMPthq2jJDsBc3EUv2bBbfOSP0n6w14NewCWTZ_DRwxVAxUG2thU2aoHIU4uC2Aa8HExOLYrch60pBTph8ZGj1x78NShw2DHVQgOtZGImirdooEv5KzP4Td6Igea13TcH5kprJ1tk0kY4k1ofAZBV1sP1g0ukUiRVkJ00pj20BDW5FI64bYzqBmc3UFHDh4GW_l8sJWxx35IRDo0qY4uhrzkq0QZvMJtoBZex-V_HVe_5N9_TQuP0ApfOXy4fTwcaD-eXb1_f-IKE1K_G_DefJ_DzePDp6sUF5meO6pkJNPQcTUl9vqXm-sxMUNkEVESQbp8YpOHDD_KLdv1sBLxDA6aw-06UZiaBe0hso86EZoB-u3YSdIF1UejTrRNnTbJi7DOTzbyoPT58mK__ztTRvN28qgYeVSEc4mVB2difp114iqDe-0zFexJ0GGtv4Vt5hODM4t_Ax9Mb7yRzOJ_cTtn2y6oVDwLtHiDOXw8adrJ7Q75URXyzHXIf6picZEpX6EhVczy5X7_FTXJ5lZUBwAA) · [Graph JSON](../graphs/bar-chart-audit.noodle-graph.json) · [Samples and scores](../evidence/bar-chart-audit/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Chart image** on the canvas or use the magnifier beside its name in **Outline**. Upload a single-series bar chart. In Source table, replace the sample title, unit and category values. Use one line per category in any order. To follow the worked example, download the [sample image](../evidence/bar-chart-audit/coffee.png) and keep the supplied text.
2. This workflow has 1 model step. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Compare the Chart and Source columns. Look for missing bars and check any question marks by eye.

Use a chart and data you can share with the model. This checks printed labels only. Inspect the bar lengths and axis yourself.

## Check the result

The chart said Sunday orders and showed 86 cups for Latte. The source said Saturday and 68 cups. Flat white had no printed number, so the report flagged it for review. [Run notes](../graphs/bar-chart-audit.NOTE.txt#L6)

Find Flat white in the sample chart. Is 31 printed above that bar or only in the source table? Look for a missing category and a new one before opening the list of corrections.

## Inputs

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Chart image | [coffee.png](../evidence/bar-chart-audit/coffee.png) | `chart.image` |
| Source table | Title: Saturday orders Unit: cups Espresso: 27 Latte: 68 Cappuccino: 45 Flat white: 31 Cold brew: 84 Mocha: 19 | `brief.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 3 steps. The next table lists the same connections.](maps/bar-chart-audit.svg)

</details>

<details>
<summary>How the 3 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Chart image | Supply a picture | — |
| 2. Source table | Supply text | — |
| 3. List corrections | Write a response | Chart image<br>Source table |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 3. List corrections | `tencent/hy4.1-flash` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_bar_chart_audit.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_bar_chart_audit.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/bar-chart-audit.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/bar-chart-audit.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves the selected results without repeating the model calls.

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

The commands use the sample from this repository. To try your own file, replace the path after `@`.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named file. Upload a single-series bar chart. In Source table, replace the sample title, unit and category values. Use one line per category in any order.

**Source table** → `input.txt`

~~~text
Title: Saturday orders
Unit: cups
Espresso: 27
Latte: 68
Cappuccino: 45
Flat white: 31
Cold brew: 84
Mocha: 19
~~~

Add this option before `--out` in one command below. Keep the file inputs.

`--input brief.text=@input.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/bar-chart-audit.noodle-graph.json \
  --input chart.image=@evidence/bar-chart-audit/coffee.png \
  --save-step checker \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/bar-chart-audit.noodle-graph.json \
  --input chart.image=@evidence/bar-chart-audit/coffee.png \
  --save-step checker \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths and final text. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 3. List corrections | Read in the terminal · `step-checker.txt` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
