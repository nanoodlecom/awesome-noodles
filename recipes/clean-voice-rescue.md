# Clean up a noisy voice note

Paste a public WAV link to isolate the speaker and compare transcripts before and after cleanup.

[Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA61UTW_bMAz9KwTPauokTVroNuw0YMAKFNgH1h4Yi0mEypIhyXaCIv99kNXEbtrsMOxkWaLee-Qj9YItyqlA6xQHlL9fUCuUWE5RYNzXnNauqthGFGipShsPkXyELXtGgTuU80LgHuWsENihnKfvWrNRAeULls44jxL3bIzrEirvIkr8bJgsNDUQWKfDHlqnSwbrIj_aR3tPITIQ1M3K6BJ-fPoORttniA50cIYiQ9wyhJrpmT2QVVC6qibPED3ZUHpdxwArXjvP_TGtI3soE21TTxJHzqPTcQv3mcZz6bzSdjOBe0N7WLm4hdLoOgDFTEgVQ-tMU_EEvuoQ2SZN6aimJnAQaW1PYsjuoXNehT5kLE3pQBvPDM5O8HAQr5X31A2lp6Y2jtRQ-nOdrwYsewPmN68OTMcODNC5GAP6Uc2KB4JvXm-0JTOSmjmmsyLbfCRZLMY2V06xQYlsuGVraBWuM_RVO0eBhuymoU3OKbpRvr0ho2ZLv30rDJq-ZMMVHPd3KG9mOefb-eKDnE9yWmZ13WNeUaO0Q4GNTwcjBR2145roamBObbd2Hh6OVdqhvJvNeubl8i4zF2-YQ2oqlIVAw3YTtylg4Oqb8O8O9IPB6rIBy-L_OPAkMI3UaOpNmvq1d1XCSy_CqR9rl5LCXMODwOhGIae-eht1StrM_gn22BmXUOfvUT--coab_b6EevMe9aMLZ5hHX89QnwTaBHubSq1QLgS2mrt0sSb7M7-ZNdlfeRVKMoyymNzeHQ5_APagjIKaBQAA) · [Graph JSON](../graphs/clean-voice-rescue.noodle-graph.json) · [Samples and scores](../evidence/clean-voice-rescue/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Public recording** on the canvas or use the magnifier beside its name in **Outline**. Paste a direct HTTPS link under “or a public link”. Use a WAV up to 30 seconds and under 3 MB with a name, number or time you can check. Copy the [sample URL](https://raw.githubusercontent.com/nanoodlecom/awesome-noodles/b01a69782703677beba1799394f1ce7b4d8ad765/evidence/clean-voice-rescue/ferry-noisy.wav) to try the saved recording.
2. This workflow has 3 model steps. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Play both clips at the same volume. Listen to the pauses, then compare any words the transcripts disagree on.

Use only non-sensitive audio you may share. Local uploads cannot reach the cleaner. The cleaned transcript covers the first 30 seconds.

## Check the result

The motor grew quieter and both transcripts kept gate 7 and 9:15. The cleaned transcript changed “blue ticket” to “boat ticket”. Both versions of the kitchen note matched all 16 words. [Run notes](../graphs/clean-voice-rescue.NOTE.txt#L8)

Play the two ferry clips before reading the transcripts. Write down the last two words you hear in each. Compare them with the clean reference, then listen to the pauses in the kitchen clips.

## Inputs

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Public recording | [ferry-noisy.wav](https://raw.githubusercontent.com/nanoodlecom/awesome-noodles/b01a69782703677beba1799394f1ce7b4d8ad765/evidence/clean-voice-rescue/ferry-noisy.wav) | `raw.audio` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 5 steps. The next table lists the same connections.](maps/clean-voice-rescue.svg)

</details>

<details>
<summary>How the 5 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Public recording | Supply audio | — |
| 2. Original transcript | Transcribe audio | Public recording |
| 3. Isolated voice | Isolate a voice | Public recording |
| 4. WAV for Scribe | Trim audio | Isolated voice |
| 5. Cleaned transcript | Transcribe audio | WAV for Scribe |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 2. Original transcript | `elevenlabs/scribe-v3` |
| 3. Isolated voice | `veed/clean-audio` |
| 5. Cleaned transcript | `elevenlabs/scribe-v3` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_clean_voice_rescue.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_clean_voice_rescue.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/clean-voice-rescue.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/clean-voice-rescue.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves the selected results without repeating the model calls.

Install FFmpeg with ffprobe for the local media steps. Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

The commands use the public sample URL. Replace it with a direct HTTPS link to audio you have permission to share. Leave off the `@`.

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/clean-voice-rescue.noodle-graph.json \
  --input raw.audio=https://raw.githubusercontent.com/nanoodlecom/awesome-noodles/b01a69782703677beba1799394f1ce7b4d8ad765/evidence/clean-voice-rescue/ferry-noisy.wav \
  --save-step before --save-step clean \
  --save-step wav --save-step after \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/clean-voice-rescue.noodle-graph.json \
  --input raw.audio=https://raw.githubusercontent.com/nanoodlecom/awesome-noodles/b01a69782703677beba1799394f1ce7b4d8ad765/evidence/clean-voice-rescue/ferry-noisy.wav \
  --save-step before --save-step clean \
  --save-step wav --save-step after \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths and final text. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 2. Original transcript | Read in the terminal · `step-before.txt` |
| 3. Isolated voice | Audio · `step-clean` |
| 4. WAV for Scribe | Audio · `step-wav` |
| 5. Cleaned transcript | Read in the terminal · `step-after.txt` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
