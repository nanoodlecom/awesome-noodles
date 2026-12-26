# Turn timed lines into subtitles

Paste a rough transcript with start and end times. Get punctuated SRT subtitles with line breaks for small screens.

[Try without a key](https://nanoodle.com/examples/library/play/caption-the-clip/) · [Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA21WUW_bNhD-Kze-rAUUzk7spvXDhiLN1qJrUSQeNqDuAy2eLMLUUTue4rhF_vtwlJ04wJ4s0STv7vu--04_zJ1ZTCtDyWM2i68_TPBmYeqpqYzse9Tn1HVIYipDrtOFW3Es0CKjqcy9WcwmldmbxeWkMjuzuLiYVKYJGH02ix9G8F7MwiwHJpDQoYcYCDMEkgR5WEuQiHlFK_risiA44DRsWhB2lGsOvcAuSAu5BHXkAcmXm7KFP1CgH6iWwQl6uL1ZPl05HtNgsGZ02wxNYsidixFyzYiUrYYdqymbl0_5Wbhqsd6CtAhN4DyGji4L1ANmcBsXKAvs08DHbG7Q-XJgrNDFNPhKFwiyu8Pyl8IBLkPtegmJss0s1lSmTjGxWZg9xph25uGhOjCx5oDNExkFzkcmThI-UDGbP-Picv4_XEzsOUztxQy-rjFG4ECb_G1FUzuHOZAmmCX1Jd1uyDh0kBqIKQsM3ZoxRpdXNLfnc3hjp-dzaF0GR_tECBmRwMFYBehKAdbBLiWPBK0jH3FFb-wFTKcQ5OcMHDatwBrbQF7xXNF0as9nMJ3ZyznsXBCQ1ulOzUjvDGM2geB8Mrlc0XQO01f2Ar76lDhDHVNGLeiVnc1heqmZbhF7CGIeKpPDdzyB4_z16ye0ldsnsGPsTlR_Kq4R7TfTZ2jPzmenaHfJYzQL04Us7KILvxyezuZnTXS5NZXJ-yzYmYW5SnSHLKXEISMrLmMfFIpPukES9NEFgtthfRN6eKESevmUmoXrO-Q9UKJ1dLQFTjsIGW6Xb2-WcP35HSyv_1lWIzFFuQqkxzp0LkLGOpHP0HDq4DtyghdDrzGlZURo2NWqWxfBh02Q_NLCktEJaFtppKPAvRNXAeEdsr5qs_BQj5pf0Q2KGkKiuAcaujXyoX3XMdXbXAEl-OR469OOKmjReRUpJIaDGzneW7i-d7XEfdFEOQg9smZRaUmJPbI-1XHQ42NragfnNrHoPgufS_Cx3CkkgiAZ0o5KU1lYtjh2RPGRkOH9-8WnT4vb26rrOjg7-_X5wpCPcVBTgzz0fQzon7uXhSPbR7STojR_M5piF2gQLMW2aeBs4cvBV47oa576PnbOIzkjIxY-F9BzGxqpVEXkK-iQN6hX4r2cGOhbP958sCNYo_ZtsTpUy3Iwami0UZSd9vfIkV3R72qoPWLdVuC8h4wkSLVel7HccjTnkMjCleuDuBi-j1bYc6I0EHywcE0eHPw7YC5ZFGn-Vi5I0uIxyLhutYqfLHxhzMh3CFjkvkvsK2DsUYJeUoHrUxZOfYsVuLpGkgpclwYaiQgeSUITkB_FYuFdAkoCjDsOgtXYd9FJgS7QHZJY-LNAs2ZXb1HHTlaI80h53Kvaj7zbFX05jifo3ZB1LDRSQgonP9SSeA99yy4rHR_VpQ5vIGmDWv2R0AMjBI4l1LGk1DP2KZeC1Vs3Kj9txpO5Z-Fvdv24Sk4G1i7vXa3Cdjy6fPA-IoQG3KMS8L5G9BkuXkHdOhUeqhT_UmIFOvVf2aXDqEvN832Arm4fhdjHIGUEsLfwoSkjflemRheydkxVGiC6vtf8EwPrwYwHmSqtT3Zx9f766iMsP3z68PkPaJIOGvSw3pfO1YtHP9GhyuhyokCb66ZJrKNPZ2tlBLseWbFAs5hUpnP3y7RFymZxPptMTmfE0aCnr2cPD98qEwNtT76Ton4nqXnoXv2GOpnY_RiyTJmHykg62XOYM4ctPaeuF3MI4McPMv29ePgPxvcNxqAJAAA) · [Graph JSON](../graphs/caption-the-clip.noodle-graph.json) · [Samples and scores](../evidence/caption-the-clip/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Timed lines** on the canvas or use the magnifier beside its name in **Outline**. In Timed lines, put the start and end in seconds before each caption. Add “18 20.5 is this my stop” after the last line.
2. This workflow has 1 model step. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Check the first and last cues against your times. Read the lines aloud, then save the text as captions.srt.

Use short excerpts with nonoverlapping times. Only the transcript goes to the model. Verify the words and timing against your recording before publishing.

## Check the result

Both models kept all seven cues. Mistral first ended a line with “of”. After a prompt change it kept “the museum of lost umbrellas” together and still ended with “Keep it.” [Run notes](../graphs/caption-the-clip.NOTE.txt#L8)

Open the offline subtitle preview. Pick Lost umbrellas, jump to Last cue and check that “Keep it.” runs from 16.450 to 17.250 seconds. Try changing the end time in the SRT text.

## Inputs

An ellipsis marks a shortened sample. In **Outline**, expand the input and choose **Read text** for the full prompt.

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Timed lines | 0.2 1.34 &#91;bell rings&#93; 1.5 5 next stop the museum of lost umbrellas 5.25 9.125 has anyone seen a yellow one… | `brief.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 2 steps. The next table lists the same connections.](maps/caption-the-clip.svg)

</details>

<details>
<summary>How the 2 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Timed lines | Supply text | — |
| 2. SRT subtitles | Write a response | Timed lines |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 2. SRT subtitles | `mistralai/mistral-5-flash` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_caption_the_clip.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_caption_the_clip.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/caption-the-clip.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/caption-the-clip.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves the selected results without repeating the model calls.

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named file. In Timed lines, put the start and end in seconds before each caption. Add “18 20.5 is this my stop” after the last line.

**Timed lines** → `input.txt`

~~~text
0.2 1.34 [bell rings]
1.5 5 next stop the museum of lost umbrellas
5.25 9.125 has anyone seen a yellow one with a wooden handle
9.3 11 it's right behind you
11.24 14.75 wait that's the one i lost in 2007
15 16.3 [doors close]
16.45 17.25 keep it
~~~

Add this option before `--out` in one command below.

`--input brief.text=@input.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/caption-the-clip.noodle-graph.json \
  --save-step cues \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/caption-the-clip.noodle-graph.json \
  --save-step cues \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths and final text. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 2. SRT subtitles | Read in the terminal · `step-cues.txt` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
