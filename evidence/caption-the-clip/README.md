# Turn timed lines into subtitles

[Open the offline preview](preview.html) with **Download raw file** on GitHub. Open the saved HTML in a browser, press **Play**, then tap **Last cue**. Try editing the text and saving a new SRT. You can also preview it over a local video. The preview works offline without a key.

| Sample | Timed lines | SubRip subtitles |
| --- | --- | --- |
| Lost umbrellas | [Transcript](umbrella.txt) | [Download SRT](umbrella.srt) |
| Wrong parcel | [Transcript](parcel.txt) | [Download SRT](parcel.srt) |

![A yellow umbrella above a two-line subtitle asking about its wooden handle.](screen.png)

## Use your own lines

In the [recipe](../../recipes/caption-the-clip.md), put one caption on each row of **Timed lines**. Give its start and end in seconds, then its words. Include bracketed sounds where they belong.

```text
11.24 14.75 wait that's the one i lost in 2007
15 16.3 [doors close]
16.45 17.25 keep it
```

Run once. Paste **SRT subtitles** into the preview or save the text as `captions.srt` in UTF-8. The clock uses hours, minutes, seconds and milliseconds. The last cue lasts just 800 milliseconds.

```srt
7
00:00:16,450 --> 00:00:17,250
Keep it.
```

Use short excerpts and allow time to read each line. The model receives your text only. Check the timing against the actual recording and confirm every name, number and sound before publishing.

<details>
<summary>Run from the terminal</summary>

From the repository root, this example uses your NanoGPT account for one paid model call. Install FFprobe for the local check and use a fresh output folder. The runner writes plain text to `step-cues.txt`. Save that file with the extension `.srt` after checking it.

```sh
nanoodle-py run graphs/caption-the-clip.noodle-graph.json \
  --input brief.text=@evidence/caption-the-clip/parcel.txt \
  --save-step cues --out parcel-result
python3 evidence/caption-the-clip/score.py \
  evidence/caption-the-clip/parcel.txt parcel-result/step-cues.txt
```

</details>

## What changed on December 26, 2026

Each numbered subtitle had to preserve the words and both timestamps, including the last line. Our targets were at most two lines of 36 characters each and 17 characters per second. We also checked questions, capitalization and sound cues. FFprobe independently read the packet times.

| Run | Cues passed | Last cue | Metered USD |
| --- | ---: | --- | ---: |
| [Kimi K3.2 Flash](umbrella-kimi.srt) | 7/7 | Kept | 0.000445200 |
| [Mistral 5 Flash](umbrella-mistral.srt) | 7/7 | Kept | 0.000388530 |
| [Mistral with phrase guidance](umbrella.srt) | 7/7 | Kept | 0.000343965 |
| [Same graph on Wrong parcel](parcel.srt) | 7/7 | Kept | 0.000346800 |

The first comparison changed only the model. Both cleared the technical checks. Mistral cost 12.7% less in that pair, but its second cue broke after “of” and skipped the pause after “Next stop”. We added a check for those two issues and tried this instruction once.

> Punctuate pauses after introductory phrases. Keep phrases together. Never leave an article or preposition hanging at a line break.

This moved the whole museum name to the second line. We fixed the prompt before trying Wrong parcel. In the new transcript the third cue crossed a minute boundary, starting at 59.625 seconds and ending at 63.250. The output preserved both instances of “no”, the shelf code B12, the price $7.50 and the final word “Twice.”

A separate [input with a five-millisecond overlap](overlap.txt) returned [CHECK TIMING 2](warning.txt) for the right row. The five metered calls cost $0.001600275 together. The [trial record](trials.json) includes the counts and costs. These short examples test text formatting only. They cannot establish that a caption matches actual speech.

To check the saved replies offline, run the [scorer](score.py) with Python 3 and FFprobe installed.

```sh
python3 evidence/caption-the-clip/score.py
```

To check your own files, add two arguments, the transcript and then the SRT. The scorer checks the supplied text and timing. Only the included examples have answer keys for question marks.
