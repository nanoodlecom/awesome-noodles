# Read a staff one beat at a time

Try the exercises before opening the answers. Read one bar at a time and tap once for every slot. Say a pitch at each new note. A dash means keep holding through that beat.

## Four taps per bar

[Download the first exercise](lower.png) and find the two hollow notes.

![Two measures on a treble staff with a four-four time signature](lower.png)

<details>
<summary>Show the four-beat answer</summary>

```text
Bar 1 | A4 G4 E4 -
Bar 2 | F4 - A4 B4
```

The last oval in the first bar sits on the bottom line. The first oval in the next bar sits in the space just above that line. Hold each of these notes for two beats.

</details>

## Three taps per bar

[Download the second exercise](upper.png). This time the stems point down. Follow the oval centers.

![Two measures on a treble staff with a three-four time signature](upper.png)

<details>
<summary>Show the three-beat answer</summary>

```text
Bar 1 | F5 C5 -
Bar 2 | D5 E5 B4
```

The first and last notes sit on different lines. Count down from the top line F5 to the middle line B4.

</details>

## Try another exercise

Open [the recipe](../../recipes/sheet-music-check.md), choose **Portable link** and upload a clear, straight crop of one or two complete treble bars. Include the clef and time signature. Use 3/4 or 4/4, natural pitches E4 through F5, and single quarter and half notes only. The reader sends the picture to the model. Use a page you can share.

A question mark means the reader is uncertain. If it asks for RETAKE, check the crop and notation. Compare even a confident reading by eye. From bottom to top, the lines are E4, G4, B4, D5, F5 and the spaces are F4, A4, C5, E5.

To run the first exercise from the repository root with [the Python runner](../../recipes/README.md#current-runners), set your NanoGPT key in the environment. A live reading can spend credit.

```sh
nanoodle-py run graphs/sheet-music-check.noodle-graph.json \
  --input sheet.image=@evidence/sheet-music-check/lower.png
```

## How the reader was chosen

On December 26, 2026, we compared three readings of the same 4/4 exercise. We wrote both exercises and fixed the [answer keys and image hashes](key.json) before the first run. The choice depended first on notes with **both** pitch and duration correct, then on exact beat slots and finally on cost. We wanted every note and beat correct on both exercises.

The first prompt specified the task and output format. The guided version added the line and space names, head-fill rules and a check on bar lengths. We then kept that prompt and changed the model. The 3/4 exercise came last, after model selection.

| Exercise | Reader | Pitch | Duration | Both | Beat slots | Complete bars | Measured USD |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 4/4 | Kimi K3.2 Flash | 1/6 | 6/6 | 1/6 | 3/8 | 0/2 | 0.0003327 |
| 4/4 | Kimi K3.2 Flash with guidance | 3/8 | 4/8 | 3/8 | 5/10 | 1/3 | 0.0004134 |
| 4/4 | Gemini 4 Helium with guidance | 6/6 | 6/6 | 6/6 | 8/8 | 2/2 | 0.005064 |
| 3/4 held out | Gemini 4 Helium with guidance | 5/5 | 5/5 | 5/5 | 6/6 | 2/2 | 0.004818 |

The guided Kimi reading added a third bar. The [scorer](score.py) compares notes by position within each bar and counts the larger number of notes in that bar, so invented notes cost points. The same rule applies to beat slots and bars. A note followed by a dash lasts two beats. A misplaced hold can leave pitch correct while changing duration.

Guided Gemini got the pitch and duration right for all 11 notes and matched all 14 beat slots. The four runs cost $0.0106281 in total. These are two clean, original teaching examples with large notes. They say little about photographs, handwriting or full pages. Only the two-bar default request was measured with live models.

Run the following command offline from the repository root to verify the image hashes and rescore the [saved readings](readings.json).

```sh
python3 evidence/sheet-music-check/score.py
```
