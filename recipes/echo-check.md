# Make a game countdown

Turn a sound into a two-second countdown. Save the full cue and a separate hit for a button or a pickup.

[Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA51Uy3LbRhD8lak5r2EA4kPCxeVE8c0pV0mHpGwflosBseZiB9ldkGKp-O-pBfiASIlOfAOLg-6e7sY84xqLTKDlkjwWX59Rl1igylBg2LYUn7lpyAYU-ITFJBW4xSK_FWhlE_9-CNIFqMkRCtxgcZNOBVaaTOmxeMZATwEL_CxXBBKWsiFQ3NlQ8sZ-s9_sY-csSPDc2RK0DQwSwobfeVJsy9NsAg9yTRBqgqozBlRHIG0ZX6VWOhkIah2gYgcSFl0IbKF_brVadW0SuQapGx1qeOj5PHdOUQKPsgVp2C4T-Oh6EkdQcecipodamqon6iXJVrrwAe6ZPJBUNSwpwD-dpkDuA3wxcguftPOh18MWIgJvLCyoYkfgqPPaLkGHBAUqNuywwC0Zwxvc7cQ-AU8haLs8xdAbOc5gkqenEEbrXIvB19K1UHMkgw1zuTCsVrCyrFZ-xB50c518np0a8Psho2vMxyEIuiG3D5yqilRI4I8nqYLZ9p5fyMhf1XFz2wu5y6ZHIY_9eF-LkpTcDnry6e0remSIiQaS5RayPIXfvnwWQ5x92rFnazZdQ8DDr9bRWnPngS0l-4QNd6U49MJzFQSEWrtyqIPo1wk1VFLbkMC924K2pV7rspMGlNFqFeEgcJAGvDZkYxv_ZGg6r5WANWtFPvZ4IdVq6aJnycifH-nJmh-s7d6aST4U5O6U0T155fRi-IAG1_fuxEBP7nhqsUAYc2Svccxng_2zdNyDpjUUBg7V7YuY55PrBG1058TRrz6QZFk6sEwm51XvKc57l4-JGi7JYIFkaE3WyIV_33fu3bC9f7--QYFl52TQbLHAfKRpUH8ondMNHvk_7a8PvtgqXhYsMOZhyC5DHQGTHHfDItN0tr-b6WDK7fzIVevwJtfhjvycLE2yc7L53Ynsu0Cj7Wp04k3MtXLcRMh4_l8cnZZ7iv5j2QkMPJrqW7cfWIxMM_kl4vGQ_FdAOQa8uQTs63gN7FCn_UzruGnDGHTyCmj6M4XZGwqnb62c_w_EFybOLhHPVpJdqfkCcKjky5ET6vwXUYfunaF-F2gjbJbGVpVY3Apca9rE91pp_8IiuxPx6e_YRoFeSUNYpMlsutv9C_hmpU9yCAAA) · [Graph JSON](../graphs/echo-check.noodle-graph.json) · [Samples and scores](../evidence/echo-check/README.md) · [Worked check](#check-the-result)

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

Install FFmpeg with ffprobe for the local media steps. Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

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
