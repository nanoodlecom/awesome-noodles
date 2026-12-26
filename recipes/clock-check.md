# Can you catch the train?

Read two station clocks and work out whether you can walk to the platform before departure.

[Try without a key](https://nanoodle.com/examples/library/play/clock-check/) · [Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA5VV227kNgz9FUIv--K4c8kEqV8W6DbbLlAExW6KdtH0gWPTtjAyZegyziSYf19Q9tySXtA32aIOqcNzqBe1VcU8U2wr8qr480XpShWqnKtMhV1PsrZdRxxUphg7-fEloAvQkiOVqSdVXM8ytVPFfDnL1KCKpXzXmkzlVfGiAj0FVagPyLCzEUoMZQuhJQgONb9_5Ef-TFhBGCz4gEFbhtLYcuMBuYLBug3YGGBoKbTkJhCGAc0Ggk1QvcFQW9fBmmrrCCrq0YXoKBf4sd5Bhxbu7ZBDSkdYtmAsN9BKmgmICR35AEGXmxw-2MgBausGdCnkiJtK83EdHJYhnZRycvjZDtAh76DTHAN5qGwquMUtCYDv0dF7td9nE9FshxPTsTcWqxPR92lTGJ4oXqwSw4vr2zOGT2CJ0X-G-_FQ_SXozfLmX1HRb06YqZtHxN-lB9NVL7Swmt-OWlj8nRbmN2cM-Oi2tLPulMOY7pTi10NrHflowphlPl9NmrtdpjzXs4s8na3IqEJ12geHBvV30-pqdVUb9K0ko64nh4mPQs1Upjp8erAbYi8l3s7kl9_5QJ0q1FcbwUUGvNQo9PH52VAODy1BrZ0P0OsyKcS3dvCj0HVHwKI8ifJUWhHPaVu69s6fxJXBXLSy-v6oIoOBXA4_2NACOoLYO920AZDR2OZgl6RwsZEo2o_Zoif3zoMQD9oflfrGOJphaK2hQ8ocfvMEls1ujBsv5cUMxzv5HD41LH7T7IOLpfDiBeriiHVjytSeHD7VQDo5ucaSpKjIjrDCtaEMOu29nkyZjmK31k200WcwpU5gWvJs0egqA_SbVFdpxL0ONPcx-FSUON3W0ERKsPlx2iT7jy18Zf2RgNfmr53tpIcXUyCD0tmx3vkCdA1MVFGVw5fXk2E8H1rtocF-KiNEx1DrbWqDZjCahdPP1Bthpi26buzpfHHV2uhG0tPouR832DJTg0EwxvZx7NbkfP7I93ZIEI_8IAKb1j9hD_dyx0dO5p3Wd-jMDta7w_dHYR6O2B26RjOULXJD6VIGfUgFCyG_YKDj4Rzk8DM5K-KDuycsg9mB5VR-Dh81a9-O9VtOPnEBPHEgLgl6qzkIozLzEbba67UhKE2khHH0WWpeDvcWbFKTSDxXmXKE3rLm5q6urZNxY-yg9pny-pnSdDiYej5b7fd_Zcpo3py9fUbePumXxMq7eBzT_YinO2xIEIM9CzmbY8e4Zn426MziLe5hYv9_5MU58vIt8ji1p_g0d_8btne264NKpLAgLxfCTjWO9a2mQY73yH-MT1GP_HVc-RINqWKW3-z33wBClH8qUwgAAA) · [Graph JSON](../graphs/clock-check.noodle-graph.json) · [Samples and scores](../evidence/clock-check/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Now** on the canvas or use the magnifier beside its name in **Outline**. Put one upright analog clock in Now and a second in Departure. Use times less than an hour apart. Change Walk minutes to 20. To reproduce the original run, load the samples for [Now](../evidence/clock-check/gold-now.png) and [Departure](../evidence/clock-check/gold-train.png) and keep the supplied text.
2. This workflow has 1 model step. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Read each long hand to the nearest tick. Count forward to departure and subtract the walk. How many minutes do you have to spare?

This is a puzzle. A misread tick can flip the result. Use clear two-hand dials and check both readings yourself.

## Check the result

The gold clocks left 18 minutes until departure. A 16-minute walk got us to the platform two minutes early. [Run notes](../graphs/clock-check.NOTE.txt#L4)

Look at the red hand on the first clock. Count forward to 12, then add the ticks on the second clock. Would you still catch the train with a 20-minute walk?

## Inputs

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Now | [gold-now.png](../evidence/clock-check/gold-now.png) | `now.image` |
| Departure | [gold-train.png](../evidence/clock-check/gold-train.png) | `train.image` |
| Walk minutes | 16 | `ask.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 4 steps. The next table lists the same connections.](maps/clock-check.svg)

</details>

<details>
<summary>How the 4 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Now | Supply a picture | — |
| 2. Departure | Supply a picture | — |
| 3. Walk minutes | Supply text | — |
| 4. Platform result | Write a response | Now<br>Departure<br>Walk minutes |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 4. Platform result | `mistralai/mistral-5-flash` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_clock.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_clock.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/clock-check.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/clock-check.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves the selected results without repeating the model calls.

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

The commands use the samples from this repository. To try your own files, replace the paths after `@`.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named file. Put one upright analog clock in Now and a second in Departure. Use times less than an hour apart. Change Walk minutes to 20.

**Walk minutes** → `input.txt`

~~~text
16
~~~

Add this option before `--out` in one command below. Keep the file inputs.

`--input ask.text=@input.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/clock-check.noodle-graph.json \
  --input now.image=@evidence/clock-check/gold-now.png \
  --input train.image=@evidence/clock-check/gold-train.png \
  --save-step surveyor \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/clock-check.noodle-graph.json \
  --input now.image=@evidence/clock-check/gold-now.png \
  --input train.image=@evidence/clock-check/gold-train.png \
  --save-step surveyor \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths and final text. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 4. Platform result | Read in the terminal · `step-surveyor.txt` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
