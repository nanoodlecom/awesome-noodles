# Clean up a noisy voice note

Paste a public WAV link to isolate the speaker and compare transcripts before and after cleanup.

[Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA6VUy27bMBD8lcWeGUd-JQFvRU8FCjRAgD7Q5LAW1zYRiiRISrIR-N8LSralOEkP7Y0SlzOzM0u-YINyKtA6xRHl7xfUCiWWUxSY9p7z2lUV24QCLVX5x0OikGDLgVHgDuWiELhHeVMIbFHOZ4XAtWajIsoXLJ1xASXu2RjXZlTeJZT42TBZqD0QWKfjHhqnSwbrEj_aR3tPMTEQ-HpldAk_Pn0Ho-0zJAc6OkOJIW0Zomd65gBkFZSu8hQYUiAby6B9irDitQvcbdM6cYAy09Z-kjn6PlqdtnDf0wQuXVDabiZwb2gPK5e2UBrtI1DqCaliaJypK57AVx0T26wpb3mqI0eR1_YshuweWhdU7ErG0pSOtAnM4OwEDwdxdD5QO1hPtTeO1GD9pc5jALNZl8B8foxgOo5gwO7dGOBPclY8MHwLeqMtmZHWnmS6POa8OJIsl-OcK6fYoEQ23LA1tIrXPfRVM0eBhuympk3fVHKjhrtERtOWP7tZGDR96RNXcPq_Q3lX9D3fTN_r-SynYVbXHeYV1Uo7FFiHvDFS0FIz9kRXA3Oeu7UL8HByKRsxvSteUxevqGMeK5SFQMN2k7a5YCDrxvDvEXRXg9XHCZyJ_zOCJ4H5Uo3uvcn3fh1clfHym3CeSO9yU9ibeBCY3KjkPFivq85Nm9k_wZ5G4yPU-VvU949c4PaBf4S6eIv63oELzFOuF6hPAm2Gvc1WK5RLgY3mNh_0ZH-izK-lJ_urX8WSDKMsJrd3h8Mf2j9wmpwFAAA) · [Graph JSON](../graphs/clean-voice-rescue.noodle-graph.json) · [Samples and scores](../evidence/clean-voice-rescue/README.md) · [Worked check](#check-the-result)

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

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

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
