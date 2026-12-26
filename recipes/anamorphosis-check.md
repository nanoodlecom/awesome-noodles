# Make a tilt-to-read postcard

Turn a word and a scene into a long strip. Look along it from one end, then open the square reveal.

[Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA41WTY8bNwz9K4TOs67t_chibmlaoAGaJkBStEWTAz1D24o1okJxxnED__eCI3vt3XWK3mRbenx8fCT9zQ2unlUuckvZ1X9_c751tWtmrnK6S2Rn7jqK6ir31dXX88rtXH0zrdzSU2izq785pa_qavcGNwQI6oNeKV8JYQuJszYo7cf4MX7oJQLClqUFjC0g5IYigY_KgBA4riCr-DSBX5k3gOM3XmEp3AFHAoptBbqmCJwo2gnylx6FQGggDBML815RFLZe1_COs5KMESfw9vjkD99SCQRLL1mfhMuFCbUrgj6qD-MjoRZyHyEwbzII9w9UmjU1m8IlUQjeQCK8f8TL7Su3NfXmlYvYmayF5pqE3L46yG5ET8KPsp6rfn17SfZXb9_8_OEYYDp9CHCW_ClCJlUfV_8R5O5ikJfQcR8VrVYJeJFJBlSWXREaYeFXsBDMGZQC5YYTQWIflVpAtVqvmS00ZEWpoEXZmPygQpRHPwTckWTgJWgvX3r2mSARbvLkQnavQ-izCqrneErv8_SU2Wf2sWR2Mzu49rFtMyVXO7PMO_FRSwl9XAUqHuVil9EjELz57ys2GnbAsTHbQiM-J4g47KBPiaTBTPALhYHUNwg_cmgn8J4K9IgZaKAA2AibUmuChqKSVMBN06ed6aNbBl17aYsUa4KEK4Ktb03o2I6doBR1_ej3NfnV2rxMOFgbriiScJ-hEcIOOpSVj4Cjc8dX6tUytfI1gVAgJ2wIFqRbolgagVRJ8gR-Y-CBJGA61DvuwJ9VoNzQNcnxTTXmmyto_cqgWIzCJk_gMCYGP_gWBh_V2KugCZMbIYrJylHBMphxRLc8WqW0ljGnqF4IGowDWiBj1BKVSlRn7jG1_GAuTZhIYCXo4wReLnigkwYVpGCZ47H6mYNRI-l88BzHvl_2Iexg8NkvAgGu0MesQF3S3UHhvNlVx25oPXZk3cfLsVxLv3xSLqN2LjuGcCjOBH7PZd5wDDtYshRn9nECPwlujWcZLunQ4RYzovaCAZJwYrGa5Al8OBtcXZ8VFpZlIllSo9B4aQJN4HXx-YJVuSvWOxW36LTkEHg7du9hZBfXWxZaBu-hR-e3px59xV3iXBDGmp4aNdkkOfWq73BFpVlf3NwfVsyjZu24peBq15HiD12f6Wp8czV3lcv-HwOZ1ba1BhQ_ejLbV5fm4kOzH5fT2XhUIW3WJ2JCI_jIbDa7vvseNVe7cTi4yo2N6mp3PX1h5EpfutrNb-8usDktozMWX3qiMeolFrez7wp0gcWLu_tzEvbxOYlHy8rtP1Uu-Lg5-z8QTFlbwxYplkiHZWVuO-6RfeWUz66M4_hwAd3-IcEwfw532kz_F3Fxjnj9HPH87kWwowkPd5Jwl_Qc9OY56JM3xbhPgU82enzthHx7QYDvPHqK_WCOJ9ifKhcN_N6q17r6rnKDp609TRj_dPV8Wtnpr3LKDQZy9XRye7_f_wt5Ii3qBwoAAA) · [Graph JSON](../graphs/anamorphosis-check.noodle-graph.json) · [Samples and scores](../evidence/anamorphosis-check/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Poster word** on the canvas or use the magnifier beside its name in **Outline**. Try TIDE in Poster word and a breaching whale over turquoise waves in Illustration. Use three to six capital letters.
2. This workflow has 1 model step. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Open the Wide strip first. Look along its long edge until the red sun looks round, then check the spelling in Square reveal.

## Check the result

The strip turned the sun into a red streak 705 pixels wide and 59 high. After the squeeze it measured 176 by 177, with COMET above the observatory. [Run notes](../graphs/anamorphosis-check.NOTE.txt#L6)

Open the first strip and bring one short edge of the screen toward you until the sun looks round. Can you spot the shooting star before opening the square?

## Inputs

An ellipsis marks a shortened sample. In **Outline**, expand the input and choose **Read text** for the full prompt.

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Poster word | COMET | `word.text` |
| Illustration | A mountaintop observatory with a big brass telescope pointed at a shooting star, dark fir trees and layers… | `setting.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 6 steps. The next table lists the same connections.](maps/anamorphosis-check.svg)

</details>

<details>
<summary>How the 6 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source. **Join text** takes the inputs in the order shown. Its separator can include instructions.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Poster word | Supply text | — |
| 2. Illustration | Supply text | — |
| 3. Compose the print | Join text | Poster word<br>Illustration |
| 4. Print the postcard | Make a picture | Compose the print |
| 5. Wide strip | Resize a picture | Print the postcard |
| 6. Square reveal | Resize a picture | Wide strip |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 4. Print the postcard | `meta/muse-image-2` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_anamorphosis.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_anamorphosis.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/anamorphosis-check.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/anamorphosis-check.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves the selected results without repeating the model calls.

The JavaScript runner can need FFmpeg and ffprobe for local image steps. Python uses Pillow. Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named files. Try TIDE in Poster word and a breaching whale over turquoise waves in Illustration. Use three to six capital letters.

**Poster word** → `input.txt`

~~~text
COMET
~~~

**Illustration** → `input2.txt`

~~~text
A mountaintop observatory with a big brass telescope pointed at a shooting star, dark fir trees and layers of turquoise peaks.
~~~

Add these options together before `--out` in one command below.

`--input word.text=@input.txt --input setting.text=@input2.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/anamorphosis-check.noodle-graph.json \
  --save-step paint --save-step stretch \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/anamorphosis-check.noodle-graph.json \
  --save-step paint --save-step stretch \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 4. Print the postcard | Picture · `step-paint` |
| 5. Wide strip | Picture · `step-stretch` |
| 6. Square reveal | Picture · `Square_reveal` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
