# Load the midnight ferry

Pick three crates for a toy ferry. Each point of cargo lowers the boat one mark. Hit the gate mark exactly to get through.

[Try without a key](https://nanoodle.com/examples/library/play/float-check/) · [Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA51WTXPbRgz9K5i99MKwkm25tm6KqySHZppJ3Gk7VQ8QCZIbLRecXUiymtF_7-yHLDp22k5P4nChhwXewwO_qJ2aTwtluSav5n98UbpWc1VNVaHkMFB45r4nK6pQD2p-NSvUQc0vZ4Xah59ZoSz2IeyToBPoyJEqVKPJ1F7NvyihB1Fz9RNjDdIR9Lq2uu0EGnLusLIr-0FXG5DOEUHlUMhDww4QhA8pqIQlVh0MrK0AN1ChaxkM78n5iLlmFGBL0KPblPBOS3zdoqRXQA9YiTmAMLQUDh1v264M2dO191o6uEu42ksJi7qGA29dvtiewp19AFj2gxxKeE2G9_A2piC0HhYf794VgGvend58XC7fANoaEHqUqsuvPyw-fSrhjbY5gyGRUIm28daG21Idj0VmwpOItu2ZjtjQMRdXs8kzMs6lvETGe2bbo_NdCQtoHLdQdawdOKwo1ohnmvZU19q25crGwuFiZWPR09nKLuACdqTNyr6GSxC37QeSlb2DGTTaUWM0-ZX9Ea6hwg2t7BJuQbZrVMdCef0Xje50MZ2ca0a_-Yd6b26fi-_9AURXG3qx3MXdEqY3o57W2lEl7M5JjOlTjtk0JbnOPb2ZPOb41WkhELJANrTEP8nVc01GzVWvvTg0qL_PT69mrxqDvlOF8gcv1D9CIVSOvde2DaR_rXposacS7h1hkrPfDoPRVEMoC9iaA6CHRlei2aKJ8VCjYAlv9Y7AMjhCE6cj5MB6pysqV_a-o8CPFzDaEniSNEa-IktlEjjo9G5rDWNNdR6tSH0-EnQtSR7OiLSI8xHOMY1y1naR5ycOA1t6tWdXg4313XXMnvKY1bppyJGV7ARpDtGYb4xh7FkamtElF2no1y9NKKypwm1MSLnPTtdR9Qydbrt4xyqMK6Uy0VXdI2Ya7xFmnPETphbw2m4SWEgesHzlcMhYjqgpYZndaAQTPCFGn6_VJlpOTpUlE1pBFiru19piYD4aB5qhwzWJrtAAu5pcCT9bSrQM5B6VVgRZdIR1fG7Y9Rj9BdgBPYjDqK7wZ6BHXgcXnDdRcHIr4ZakC9wi-AErKr4mIqgTwW779ZOoyAK71Dl2sfTRcZYI-I6dwGDw0GwNLG1rtO_AkxWyFWWJpyuG1YIj7aTxBOlQAszewz48djgMZMP8BIML6quzStmGIXF1smDtIZtuubILW3WhNSHRKXkKQwHH--_8Y2tL-CXrKq6bmCGsKxQwhD5tqJQQe7Yt6ETwqKmheMt5wTWOe-DQ49N5CW_Y5UUT0U_6TELrguJgve2HFBg6PAoM4hsHJmGm0ESCx8NJcefAlMPpHZpSFarHh3vekPVqPr2ZTArlCD1bbdtl07ALfmt4H5yV-oEcytaRmk_Ky7Hnn4xwOrs-u_LnydmPP7O22ZAvJtGQp5OrbMnTs-0vRAIx_Yvu72lQcxV2_H08hNEG-Dx9Kdd0kpNdTfKKuT3b_93Iq7-RRx2PfxbKBAs4f0qZkCpwGWLDZ9aTpT6klsVNdSyU8ChqtKZy2OC4H2RUh7n4v-Cx2zkAx4iXzxHTPv6vaOsx2tVztHHsy2DTb1xt9hzseY_-FXKdaLIB84dAV63m14XaadqHfwxofwvKLMLT72oeJOErNFHFs5vj8W_kiCTjMwsAAA) · [Graph JSON](../graphs/float-check.noodle-graph.json) · [Samples and scores](../evidence/float-check/README.md) · [Worked check](#check-the-result)

**Avoid spoilers.** The player reveals your crossing alone. The graph produces all ten endings so you can play another round from the same log.

## Try it in the editor

1. Find **Cargo list** on the canvas or use the magnifier beside its name in **Outline**. Change Gate to 16 in Cargo list. In My ticket, enter three different letters in alphabetical order and your predicted mark.
2. This workflow has 1 model step. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Add your three weights to Empty. Below Gate means ARCH, above means REEF and a match means PASS. Find your letters in the log.

## Check the result

ACE reached the predicted mark of 18 and scraped the reef. Only ACD cleared Gate 15. One early ending gave a veil to BDE even though the veil was in A. [Run notes](../graphs/float-check.NOTE.txt#L6)

Move the gate to 16. Start at 2. A weighs 2, B weighs 3, C weighs 5, D weighs 6 and E weighs 9. Which two sets of three crates add 14?

## Inputs

An ellipsis marks a shortened sample. In **Outline**, expand the input and choose **Read text** for the full prompt.

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Cargo list | Moonmarsh. A frog choir races to a midnight wedding. Empty 2 Gate 15 A 2 veil B 3 trumpet C 5 fireflies D 6… | `setting.text` |
| My ticket | ACE 18 | `ask.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 5 steps. The next table lists the same connections.](maps/float-check.svg)

</details>

<details>
<summary>How the 5 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source. **Join text** takes the inputs in the order shown. Its separator can include instructions.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Cargo list | Supply text | — |
| 2. My ticket | Supply text | — |
| 3. Write ten endings | Write a response | Cargo list |
| 4. Attach my ticket | Join text | Cargo list<br>My ticket |
| 5. Crossing log | Join text | Attach my ticket<br>Write ten endings |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 3. Write ten endings | `mistralai/mistral-5-flash` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_float.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_float.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/float-check.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/float-check.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves the selected results without repeating the model calls.

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named files. Change Gate to 16 in Cargo list. In My ticket, enter three different letters in alphabetical order and your predicted mark.

**Cargo list** → `input.txt`

~~~text
Moonmarsh. A frog choir races to a midnight wedding.
Empty 2
Gate 15
A 2 veil
B 3 trumpet
C 5 fireflies
D 6 cake
E 9 tuba
~~~

**My ticket** → `input2.txt`

~~~text
ACE 18
~~~

Add these options together before `--out` in one command below.

`--input setting.text=@input.txt --input ask.text=@input2.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/float-check.noodle-graph.json \
  --save-step director --save-step j1 \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/float-check.noodle-graph.json \
  --save-step director --save-step j1 \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths and final text. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 3. Write ten endings | Text · `step-director.txt` |
| 5. Crossing log | Read in the terminal · `step-j1.txt` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
