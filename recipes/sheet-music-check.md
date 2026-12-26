# Read a staff one beat at a time

Turn a short treble exercise into a practice chart with one pitch per beat and a dash for each hold.

[Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA4VWYW_bNhD9Kwd-VlUnsbHNX4a0S4dhWDe0GbBh3YczdbKIUCR7PNnxOv_34Ug5dpYBAwxYEMl3d--9O-qL2Zn1VWNC7Cib9R9fjOvM2tgr0xg5JNLnOI4UxDQm4KgvPgqywEBMpjGPZr1cNOZQ__ZmfXO9aEzvyHfZrL8YoUcxa_OBsAOELNj3EAPBhlBAfyBupE_hU7ifOOiWIbKAMG08AT0SW5cJXJAICInRirMEdtAc9k6Ggpac2AES8YwbNFiHeYA-MhDaAYbou1bj1PTL0Y8lHTfillq4x1QyJOwOkCafqeBwydxyzLkCcdy38HYg-wAyoDyh-7iHEIXAY5YMso8gmHJrjsdmpjUPRHJmdko-YveM2FM6_2J2pnZxSe0ZFvPDGbQQ_gT5BjmDxFLFM8yvb_4L87lc3oMMBBvFcAEid8TPypl4R4fI5-DejxexVYoiVI28WtTQN6uTU1aXocfYkTdrs41x6-n1lkYX3Kvlq4G8mxQ2H7LQaNbmnjFky25DgLChrQuB-IVXNk_hW_g1E8TgD6WePKXkHXWQnJWJVXqurjnAnp24sNVynQBmmILwlIU68Lghn1t4Tzti6KvgTpSaLDxZcTFkiAw2BnFhohLslFULt9ZSkmLX2d21G1yAm9dLPbh8vay-nAJ6IaYOPk_IQlycOKDvi8MybEj2RKHKE0XiWHZITDOod4FyCz_0teIaKMPocnZh25S3I2GemPS9nQSidiaXlRAFtRxdipNk12kxLkO2MVEDTMkfKqEf7u5vf7xrP4UPJNrApRs9ulBSKC3J9HmiQuEGWcvVEH3kEQXeIMN7-HumU7ccKkPxgcK5oQsrOaE9197CO23tHfEBAs2tp_JREaVOBE-i7LkAU0rEFjPNWNZRENc7C9EK7qjCFbLIxtDVuLEHPPM-wyMoh57KgKne-rbMGTXQFCyxaP0lgwZCtYvzHraYMvSsYkGPo_MOGWQK1ML7CFEGYtAGLGxiV7d66qV0sNsOMhetE6ckNOXqMktB64xV7rhDfwpcPBi605J2UAs_oZJzcVBi1Z2QKcuFh4oj6mKh_8l5s8F-0SIpQ5xVdTuqS03NfjanQsTUADLB3RK-X8KbJXy3gnerFu6LGyY-6fvyXDn2bgm3S3i7grtVC7eFUOpgUJ7qwD3dKro6j-OLVdnHRt0Sqv54WaMMHKftUHwzRE8tfBQaM4x4gBRdEJiSEtHFfWjhZ7U9wo5YnEUPWTg-UL0LcsKQL1pOY8VJ9ZvsoHMFa06ZEjKWTkbOL68TbZQBK1IRHsI0bqrCWmMufqtNLKVJ-sgEXHqwzC9pdSrTmIhRh5xZm4VpzIiP99pa2azN1fVCXzFhjnroru8j6_T3cW-OjcnuLyqT-TR4r68Wx-OfjfEuPFx8LHj9WFDVdK9-SFzcdKki1jvt2BiJl5vO98fTvu3VxQXjr18i18tu3l-uq_-HTRzHJKYkHxR5pUV0Zn3TmJ2jvR5OGH4za_14SRh-r0_ZoiezXrRffXM8_gP7dLBdKwkAAA) · [Graph JSON](../graphs/sheet-music-check.noodle-graph.json) · [Samples and scores](../evidence/sheet-music-check/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Staff image** on the canvas or use the magnifier beside its name in **Outline**. Upload a clear crop of one or two complete bars, including the treble clef and time signature. Keep only quarter and half notes within the staff. To follow the worked example, download the [sample image](../evidence/sheet-music-check/lower.png) and keep the supplied text.
2. This workflow has 1 model step. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Tap a steady pulse and read across each row. Check that each hollow note lasts two taps.

Use 3/4 or 4/4 with no sharps, flats, rests or chords. Check each pitch against the oval center. A question mark signals an uncertain note. If you get RETAKE, try a clearer crop or a simpler bar.

## Check the result

The 4/4 reading matched all six notes and both holds. In the first bar, E4 starts on beat three and continues on beat four. The second bar starts with a held F4. [Run notes](../graphs/sheet-music-check.NOTE.txt#L7)

Count four taps while saying A4, G4, E4. Keep E4 going on the fourth tap. Then say F4 for two taps followed by A4 and B4.

## Inputs

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Staff image | [lower.png](../evidence/sheet-music-check/lower.png) | `sheet.image` |
| Bars to read | Read all the bars in order. | `ask.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 3 steps. The next table lists the same connections.](maps/sheet-music-check.svg)

</details>

<details>
<summary>How the 3 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Staff image | Supply a picture | — |
| 2. Bars to read | Supply text | — |
| 3. Beat chart | Write a response | Staff image<br>Bars to read |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 3. Beat chart | `google/gemini-4-helium` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_sheet_music.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_sheet_music.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/sheet-music-check.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/sheet-music-check.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves the selected results without repeating the model calls.

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

The commands use the sample from this repository. To try your own file, replace the path after `@`.

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/sheet-music-check.noodle-graph.json \
  --input sheet.image=@evidence/sheet-music-check/lower.png \
  --save-step surveyor \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/sheet-music-check.noodle-graph.json \
  --input sheet.image=@evidence/sheet-music-check/lower.png \
  --save-step surveyor \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths and final text. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 3. Beat chart | Read in the terminal · `step-surveyor.txt` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
