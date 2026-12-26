# Make a game countdown

Turn a sound into a two-second countdown. Save the full cue and a separate hit for a button or a pickup.

[Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA51UTW_bOBD9K4M5s6qk2I6jS9HdbG9dFEgOu2h7oKmRxZriaEnKjhH4vy8o-UOxE3e3Nxkevffmvad5xjUWmUDLJXksvj6jLrFAlaHAsG0pPnPTkA0o8AmLSSpwi0U-F2hlE_9-CNIFqMkRCtxgcZNOBVaaTOmxeMZATwEL_CxXBBKWsiFQ3NlQ8sZ-s9_sY-csSPDc2RK0DQwSwobfeVJsy9NsAg9yTRBqgqozBlRHIG0ZX6VWOhkIah2gYgcSFl0IbKF_brVadW0SuQapGx1qeOj5PHdOUQKPsgVp2C4T-Oh6EkdQcecipodamqon6iXJVrrwAe6ZPJBUNSwpwD-dpkDuA3wxcguftPOh18MWIgJvLCyoYkfgqPPaLkGHBAUqNuywwC0Zwxvc7cQ-AU8haLs8xdAbOc5gkqenEEbrXIvB19K1UHMkgw1zuTCsVrCyrFZ-xB50c538Njs14PdDRteYj0MQdENuHzhVFamQwB9PUgWz7T2_kJG_quNm3guZZ9OjkMd-vK9FSUpuBz35dP6KHhliooFkuYUsT-G3L5_FEGefduzZmk3XEPDwq3W01tx5YEvJPmHDXSkOvfBcBQGh1q4c6iD6dUINldQ2JHDvtqBtqde67KQBZbRaRTgIHKQBrw3Z2MY_GZrOayVgzVqRjz1eSLVauuhZMvLnR3qy5gdru7dmkg8FuTtldE9eOb0YPqDB9b07MdCTO55aLBDGHNlrHLezwf5ZOu5B0xoKA4fq9kXM88l1gja6c-LoVx9IsiwdWCaT86r3FOe9y8dEDZdksEAytCZr5MK_7zv3btjev1_foMCyczJotlhgPtI0qD-UzukGj_yf9tcHX2wVLwsWGPMwZJehjoBJjrthkWk629_NdDBlfnvkqnV4k-twR35OlibZOdnt3Ynsu0Cj7Wp04k3MtXLcRMh4_l8cnZZ7iv5j2QkMPJrqW7cfWIxMM_kl4vGQ_FdAOQa8uQTs63gN7FCn_UzruGnDGHTyCmj6M4XZGwqnb62c_w_EFybOLhHPVpJdqfkCcKjky5ET6u0vog7dO0P9LtBG2CyNrSqxmAtca9rE91pp_8IiuxPx6e_YRoFeSUNYpMlsutv9C0I4sEVyCAAA) · [Graph JSON](../graphs/echo-check.noodle-graph.json) · [Samples and scores](../evidence/echo-check/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Sound source** on the canvas or use the magnifier beside its name in **Outline**. In Sound source, swap the woodblock knocks for short high-pitched arcade laser zaps.
2. This workflow has 1 model step. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Tap along. Are there four hits half a second apart? Does each get quieter? Play First hit on its own before reusing it.

## Check the result

The woodblock countdown grew louder. The arcade zaps landed exactly half a second apart, but the third was louder than the second. The free mixer gave both a steady fade. [Run notes](../graphs/echo-check.NOTE.txt#L6)

Play the saved laser countdown, then its echo mix. Tap four times and listen for the third zap getting quieter. Try the first zap as a button sound.

## Inputs

An ellipsis marks a shortened sample. In **Outline**, expand the input and choose **Read text** for the full prompt.

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Sound source | sharp hollow woodblock knocks | `setting.text` |
| Countdown | Countdown timer sound effect. Exactly four | `timing.text` |
| Timing and decay | at a steady 120 BPM, each half the volume of the previous one. First loud, second soft, third quiet, fourth… | `timing2.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 8 steps. The next table lists the same connections.](maps/echo-check.svg)

</details>

<details>
<summary>How the 8 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source. **Join text** takes the inputs in the order shown. Its separator can include instructions.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Sound source | Supply text | — |
| 2. Countdown | Supply text | — |
| 3. Timing and decay | Supply text | — |
| 4. Describe the effect | Join text | Countdown<br>Sound source |
| 5. Complete the cue | Join text | Describe the effect<br>Timing and decay |
| 6. Sound the countdown | Make a sound effect | Complete the cue |
| 7. Full cue | Trim audio | Sound the countdown |
| 8. First hit | Trim audio | Sound the countdown |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 6. Sound the countdown | `elevenlabs/sound-effects/v3` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_echo.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_echo.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/echo-check.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/echo-check.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves the selected results without repeating the model calls.

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named file. In Sound source, swap the woodblock knocks for short high-pitched arcade laser zaps.

**Sound source** → `input.txt`

~~~text
sharp hollow woodblock knocks
~~~

Add this option before `--out` in one command below.

`--input setting.text=@input.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/echo-check.noodle-graph.json \
  --save-step paint \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/echo-check.noodle-graph.json \
  --save-step paint \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 6. Sound the countdown | Audio · `step-paint` |
| 7. Full cue | Audio · `Full_cue` |
| 8. First hit | Audio · `First_hit` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
