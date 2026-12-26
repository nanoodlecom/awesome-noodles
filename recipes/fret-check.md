# Play a chord from a diagram

Upload a guitar chord box. See where to put your fingers, which strings to skip and where to start your strum.

[Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA4VVwW7cNhD9lQEvvdCq146dQJfCTZ00KJAGTYomaHqYlUYrYilS5YysFQID-ZD25_IlxVDyagMH6I2iyDcz770ZfjJ3ptxYE2JNbMo_PxlXm9JUG2ONTD3pOnYdBTHWBOx0461gEmgpkbHmYMonV1fWTKa8OLemceRrNuUnI3QQU5o3HidAqNqYamhS7AChdrhL2H0MH8PvvY9YA8JucIJpObeNhwLeEsGoUUAi9IPAFIcEjQs7SmxhbF3VAktyYcd6hPeuBwz1eolzovkaSxq6QiPO2Y9OWni-BvuNcEnPxxFu9Xbrdi3cFnAT4D10hIHXEAgadtmNPYUCnschCHCPFTHUcQyKQVi1UEeBJiZwwtAkkgJuIAzdlhK4wK4mpSQKKL0MuJRYmHtrRlNeXp_f2wdZWkyyKjNk8lZhjvUsupw_lmXGvHi2YiLvV8Qs2hHvTcJKXEXw90AsLoavcK-fPv2G3j_HESoM8Aqqlqo9SIsC3ZRJOqqVyas8YfLTD-ZxTjykO5piWhPzvjvJSz3lZIGD7bSsvrbj5dPr0_y6WJM3pekcS0KP7vtldXZ11njk1ljDEwt1pjQf4gCSxdvSzoVAKVus18CzUxfLSEvA7nCsLDZ5a1aGahj65Hat2Fz_WR_ZKY-nNr9hHjpSr4YaUw0yBC1KXTZbMYYM6amRAt4lQoExOdFDbv7lOtwRIEONgvmm24WYCDBMajFJQ6VhWS84KeBFTIABhpAIa9x6suBCFbvek5CFEMMxnZigG7y43hNk-1lA3mc_4ywhJehdJUOiHEtZiQ3sBmJ2YZd77o_kZOGpjUmURxfO1DHgXaCc1yJmTDUluJ5rt3AFNxaewE8WLuGlhQv40cLm2JqvwtxhCpJHRJZjBlo6TNlQ21htMuTW6pkA3aCFZlPGlLsSXhfwa_ATuGbpxyoGQRfWllwwLWDfU5jFf_iDHRXwWisac7FfPv8zT5p4LO118eXzvzAoK8vVxAJD0Fzqh0N5Bq16v3DBcTuPK4R-bkj0IHkQ8UjpAU29Sek7PjZr1khax0AHrAS4xV4lghhIi5YxLnIwBaFQES_OWCFwGwfJY6_P8y5nukXmB8PbXHlOYIc9bElGosWwyMvVtTo8sqalcxxCrdvz3wLeeKxmsN5V-9neKAtykx2dRytLinvKaDwS9Str3wQGiaN6efnaFPBOfbKkdlqOtuEEW2rdkqjmUcAvGkM_Z8o1sWzhlbmsUOaKOldFHwMX8NLdEYQI3cCuAjpUlHphC35KrmLVIEpLy6PHhU476npKqM1kyvNiY02Hh3dxT4FNuXl2fm5NIuSoI-K2aWLSkevjePJW_GWNd2F_8ph7fcyVIR2D-tCfvCT9DJEniIJIPDl0MoaP53Ybc3-c0_7iMfL8nizn86Pw_7B9il0v5l6TD4p8eaFV1PNbc-do1Os9hvemvHhidfVhXnGFPlN1fXV__x_lun-tzQgAAA) · [Graph JSON](../graphs/fret-check.noodle-graph.json) · [Samples and scores](../evidence/fret-check/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Chord box** on the canvas or use the magnifier beside its name in **Outline**. Upload one upright six-string diagram with the thick nut at the top and low E on the left. In Practice question, try “How can I avoid sounding the muted string as I strum?” To follow the worked example, download the [sample image](../evidence/fret-check/amber.png) and keep the supplied text.
2. This workflow has 1 model step. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Read from low E to high E. An X means skip and a ring means open. Count spaces down to each dot for its fret. A number inside a dot names a finger.

Use a single open-position shape without a capo or a barre. Crop out unrelated material before uploading.

## Check the result

On the amber chart, the dots marked 3 and 4 both sit at fret 2. The reader put the ring finger on G, the little finger on high E and left B open. [Run notes](../graphs/fret-check.NOTE.txt#L7)

Cover those two numbers and count spaces from the thick top line. Pluck G, B and high E separately. Can you keep the open B ringing between your fingertips?

## Inputs

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Chord box | [amber.png](../evidence/fret-check/amber.png) | `chart.image` |
| Practice question | How can I check that my open strings ring clearly? | `ask.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 3 steps. The next table lists the same connections.](maps/fret-check.svg)

</details>

<details>
<summary>How the 3 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Chord box | Supply a picture | — |
| 2. Practice question | Supply text | — |
| 3. Play it string by string | Write a response | Chord box<br>Practice question |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 3. Play it string by string | `mistralai/mistral-5-flash` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_fret.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_fret.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/fret-check.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/fret-check.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves the selected results without repeating the model calls.

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

The commands use the sample from this repository. To try your own file, replace the path after `@`.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named file. Upload one upright six-string diagram with the thick nut at the top and low E on the left. In Practice question, try “How can I avoid sounding the muted string as I strum?”

**Practice question** → `input.txt`

~~~text
How can I check that my open strings ring clearly?
~~~

Add this option before `--out` in one command below. Keep the file inputs.

`--input ask.text=@input.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/fret-check.noodle-graph.json \
  --input chart.image=@evidence/fret-check/amber.png \
  --save-step surveyor \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/fret-check.noodle-graph.json \
  --input chart.image=@evidence/fret-check/amber.png \
  --save-step surveyor \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths and final text. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 3. Play it string by string | Read in the terminal · `step-surveyor.txt` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
