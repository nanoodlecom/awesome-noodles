# Tap a Morse riddle

Turn one or two words into a clue and a Morse signal. Keep the answer covered while a partner guesses.

[Try without a key](https://nanoodle.com/examples/library/play/morse-check/) · [Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA41W227bOBD9lcG87EMUNbazuQhFgbSbRYPF5qHJonvxPtDSyGZDkQI5sq0Wfu8X9Ff63k_plyyGlC9ps4sFAkSmyJnDc-bM6AMusRhlaF1FAYu_PqCusMByhBly35I8u6Yhy5ihVY0s3LHyDAvyhBmusZicZNhjMRlnuMJiMhllWGsyVcDiAzKtGQu8Vy0o-NX5QOB1VRma2qm977wFZwmcB145WDlfBdCWHSgoTUegbLU7F_TcKpPDL0Qt8EJehhV5KN2SPFWwWmhDoKBVni15mHcUAoVcMiXMK80LeBPTD4dzuFsoT_CuCwyvb27vY8a769ufchDMAm5GiqF2HhRUjuMGXnii7ZoKixzeKs3DsuwPMCNeEVkwxEw-xGOBlmRBMSgIRo5hhqUzzmOBPRnjVrjZZIMGgZi1ne-FiFTuVHh0jcdCXJ79hxIvhdaXyhjn7GG2zi-pd36fzphmn-2t10yR9KReSnh6dpEyDgnPJocJG1eRwQIbHdgro_Sz4en4x-Naro8Zhj4wNVjgK0-Ko3pG9WpmaBA9iqjtHOaqoRzuFwRdIP9DALKsPUFDIag5gRaKBzoysLQkD9oG9l3J2tmQw1VZUsuH9eZ8pa3yPVzbudFhMRSgq0WjxgWG0XgnoLbAjqUAfwsEV8AO_gRnTZ9BqQJJMrJBs15SDj87UwGt2SsIrSop6V-qVrMy-n3cIfiWyugKtG07Btdx_GdND1O89_331ogFnFJn0LXysEeYTxFu471D17amh9JVlIECo-2DxEl4Bj8r3-dTKygOMXhi8SStVcmmB17oIIrI3WnNkOjsPGURiusYGuUfulbCz4yyD5Isei6a6bncYKmXuoq61p1Jtj5k-DTdbR-RNC_Ib90tL19MrVgSnt9YJm-VCKrMUCHawtXdq5sbyCPHx4mkgfcnbfgMVJAN1CovRScpoBKU5F9M7dXt3dvrN_C8a1vyUdoE5cXUxvvIDaElP8SUy-y7UQbalqarpGQ9tVLU1Ta5vJOai6Gul-T7bYgYUocd77XrfLrA8RZlBclZgwd22FKEDDSHgRBRJGQRE-tGgAT2uo0rNi7XTnpNghhY2DiafMtUBkfnu7XBFx6OTkQ4iUG2yuHGPpEmFTHB108fD9pmrL9tVUmb_PrpY_o76KNZ1EcOf_m8S66qd6okm0oteUDqcaF4wJrDrdvaTNugK-kjEUwO12vVtCZWnIT1bgUroeFKfCC23N1mq2OtfeD4Y2u7qb2C_FgAf_m8R310jhk2an3vHsgGLHA0vjiR9klNS16JS7DAk1xGqScVnNV2fl3Xzksbftzr552u6N86_Wu3EqOLgVLbvRyfxbZ7OjmPfXd8fvpEo0-D7ZuZFmfnUOBpkEVOQtSgd50PZOocXkv7ejT7SJULYSADo-uDpS-fh7qKlSThbNfMkivSIFS1VPhRDtLRAtloDc0wU-VDjpsMg35PB8BHP17siSmVr_a8vHPa7nmR-Ty8X2MxGl-m8Xd5mobR5aNhFKjFAuVTADebvzOUnnjwwWNEpdq7RvbKx9CjAdwmzSK-TYbsDnftB-ewrfWuaflAXTN-Ivh3x56MPtxv2KIOg06-D7oto_8fcZbYsBLyTFipsDjNcKlpJWdaZX_HYnSRydMfQnKGoVSGsDjJL0abzT-tihrhQAoAAA) · [Graph JSON](../graphs/morse-check.noodle-graph.json) · [Samples and scores](../evidence/morse-check/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Riddle answer** on the canvas or use the magnifier beside its name in **Outline**. Replace Blue Balloon with Backpack. Use up to 12 letters from A to Z across one or two words.
2. This workflow has 1 model step. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Share just HINT and SEND. Tap one beat for a dot and three for a dash. Wait three beats between letters and seven at a slash.

Check the marks against the alphabet before practicing. The offline player checks a pasted Tap card and can show a bad row.

## Check the result

Both direct prompts got all 34 marks right. The chosen clue described a balloon tugging on a string. A cheaper clue suggested a ride through the clouds, and a stricter prompt returned no riddle. [Run notes](../graphs/morse-check.NOTE.txt#L6)

Open the saved player and choose Group 2. Watch the light, then tap once, hold for three beats and tap twice. Try the whole signal and pause for seven beats after E.

## Inputs

An ellipsis marks a shortened sample. In **Outline**, expand the input and choose **Read text** for the full prompt.

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Riddle answer | Blue Balloon | `setting.text` |
| How to play | Share HINT and SEND. Keep ANSWER and the rows for yourself. Hold one beat for each █, lift for each ·, then… | `guide.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 4 steps. The next table lists the same connections.](maps/morse-check.svg)

</details>

<details>
<summary>How the 4 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source. **Join text** takes the inputs in the order shown. Its separator can include instructions.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Riddle answer | Supply text | — |
| 2. How to play | Supply text | — |
| 3. Write the riddle | Write a response | Riddle answer |
| 4. Tap card | Join text | Write the riddle<br>How to play |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 3. Write the riddle | `mistralai/mistral-5-flash` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_morse.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_morse.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/morse-check.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/morse-check.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves the selected results without repeating the model calls.

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named file. Replace Blue Balloon with Backpack. Use up to 12 letters from A to Z across one or two words.

**Riddle answer** → `input.txt`

~~~text
Blue Balloon
~~~

Add this option before `--out` in one command below.

`--input setting.text=@input.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/morse-check.noodle-graph.json \
  --save-step surveyor --save-step card \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/morse-check.noodle-graph.json \
  --save-step surveyor --save-step card \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths and final text. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 3. Write the riddle | Text · `step-surveyor.txt` |
| 4. Tap card | Read in the terminal · `step-card.txt` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
