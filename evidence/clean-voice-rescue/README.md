# Can you still hear the ticket color?

Play the ferry clips at the same volume. Listen to the motor before the first word, then write down the last two words. Check them against the reference. In the kitchen, listen for taps between instructions.

| Clip | Noisy input | VEED cleanup | Clean reference |
| --- | --- | --- | --- |
| Ferry, 5.24 seconds | [Motor and wind](https://raw.githubusercontent.com/nanoodlecom/awesome-noodles/b01a69782703677beba1799394f1ce7b4d8ad765/evidence/clean-voice-rescue/ferry-noisy.wav) | [Isolated voice](ferry-veed.wav) | [Original line](ferry-reference.wav) |
| Kitchen, 5.48 seconds | [Hiss and taps](https://raw.githubusercontent.com/nanoodlecom/awesome-noodles/b01a69782703677beba1799394f1ce7b4d8ad765/evidence/clean-voice-rescue/kitchen-noisy.wav) | [Isolated voice](kitchen-veed.wav) | [Original line](kitchen-reference.wav) |

**The motor faded, but the ticket changed.** Scribe v3 heard “blue ticket” on the noisy ferry clip and “boat ticket” after cleanup. Both versions kept gate 7 and 9:15. In the kitchen, both transcripts matched all 16 words. The cleaner reduced noise in both tests. Neither transcript gained a correct word.

## Try the graph

Paste either noisy input link under **or a public link** in **Public recording**. Use a direct HTTPS link to a non-sensitive WAV you can share, up to 30 seconds and under 3 MB. Local files cannot reach the cleaner. **Isolated voice** has the full output. Compare the two transcripts wherever they disagree.

With a configured Nanoodle CLI and FFmpeg, run from the repository root. This uses model credit.

```sh
nanoodle run graphs/clean-voice-rescue.noodle-graph.json \
  --input raw.audio=https://raw.githubusercontent.com/nanoodlecom/awesome-noodles/b01a69782703677beba1799394f1ce7b4d8ad765/evidence/clean-voice-rescue/ferry-noisy.wav \
  --save-step clean --out ./voice
```

## What changed on December 26, 2026

The target was a gain of at least 3 dB in scale-invariant signal-to-distortion ratio (SI-SDR), both key details in the cleaned transcript and no increase in word errors. Higher SI-SDR means a closer match to the original waveform after accounting for volume. I checked “gate seven” and “nine fifteen” on the ferry and “half a cup” and “twelve minutes” in the kitchen.

| Clip | Cleaner | Recognizer | SI-SDR gain | Word errors before → after | Details after | Target |
| --- | --- | --- | ---: | ---: | ---: | --- |
| Ferry | [ElevenLabs](ferry-elevenlabs.wav) | Voxtral Small Transcribe 3 | +0.76 dB | 0 → 3 of 15 | 1/2 | Missed |
| Ferry | VEED | Voxtral Small Transcribe 3 | +9.17 dB | 0 → 3 of 15 | 2/2 | Missed |
| Ferry | VEED | MAI-Transcribe 2.5 | +9.17 dB | 0 → 3 of 15 | 2/2 | Missed |
| Ferry | VEED | Gemini Transcribe 1 | +9.17 dB | 4 → 4 of 15 | 1/2 | Missed |
| Ferry | VEED | Scribe v3 | +9.17 dB | 0 → 1 of 15 | 2/2 | Missed |
| Kitchen, held out | VEED | Scribe v3 | +16.16 dB | 0 → 0 of 16 | 2/2 | Passed |

Neither initial cleaner met all three criteria. VEED kept both details and improved the signal most, so I tried three more recognizers on the same ferry audio. Scribe made the fewest errors while preserving both details. The improvement came from switching recognizers. I kept that pair and ran the complete graph once on the kitchen clip.

Voxtral rejected ElevenLabs’ MP3 with the filename extension `.mpeg`. Scribe rejected VEED’s FLAC. I converted each affected output to WAV locally and completed only the missing transcription. The graph now does this conversion for Scribe with a 30-second Trim audio step. The kitchen run reported `$0.01375` for cleaning and omitted transcription charges. The balance changed by about `$0.01708` during that run, which may include other activity.

## Check the numbers offline

I used two stock Voxtral TTS 3 voices to read original lines. I added synthetic noise locally at −5 dB and −2 dB signal-to-noise ratios over the full clips. The graph uses the recording itself. The recognizers received no script or hints. Two synthetic clips cannot establish performance on real speakers or prove speaker identity.

[measure.py](measure.py) compares 16 kHz mono WAVs against the clean references. It removes the mean, aligns one delay within 250 milliseconds, zero-pads unmatched ends and fits one gain. Word error rate counts substitutions, deletions and insertions against the scripts in [transcripts.json](transcripts.json). It ignores case and punctuation and expands digits in the test phrases.

With NumPy and SciPy installed, run this from the repository root. It uses the supplied audio and transcripts without any provider calls.

```sh
python evidence/clean-voice-rescue/measure.py
```
