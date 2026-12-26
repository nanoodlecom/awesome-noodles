# Play a chord from a diagram

Drop [Amber](amber.png) into **Chord box** in the [recipe](../../recipes/fret-check.md). Or pick up your guitar and try the saved reading here.

| Amber | What the reader returned |
| --- | --- |
| ![Amber guitar diagram. The open B sits between the dots marked 3 and 4.](amber.png) | 6 low E - mute<br>5 A - fret 2, middle finger<br>4 D - fret 1, index finger<br>3 G - fret 2, ring finger<br>2 B - open<br>1 high E - fret 2, pinky<br>Start on string 5. |

> Pick the open B string alone and listen for a clear, sustained note. If it buzzes or stops, adjust your nearby fingertips so they do not touch that string.

Dots **3** and **4** both sit at fret 2. The numbers name fingers. Count spaces below the thick line to find the fret.

## Try another shape

Read left to right from low E to high E. In this key, `X` means mute, `0` means open and digits 1 to 3 give the fret.

| Drawing | Actions | Start | What to check |
| --- | --- | --- | --- |
| [Amber](amber.png) | `X21202` | 5 | Open B between two fretted strings |
| [Indigo](indigo.png) | `XX0230` | 4 | Two skips and two plain dots |
| [Rose](rose.png) | `320003` | 6 | All six strings sound |
| [Ink](ink.png) | `X02030` | 5 | Narrower, hand-drawn grid |
| [Fern](fern.png) | `XX0232` | 4 | Two skips and three finger numbers |

Try Ink with “How can I avoid sounding the muted string as I strum?” Place the pick between low E and A. Sweep from A toward high E. On Fern, move the starting point one gap over, between A and D.

## How the reader improved

On 26 December 2026 we compared readings against the keys for these original drawings. Each model received only a picture and a question. We required six correct actions and the right starting string per picture.

| Amber and Indigo | Actions | Starts | Fingers | Metered USD |
| --- | ---: | ---: | ---: | ---: |
| Mistral 5 Flash, direct reading | 12/12 | 2/2 | 4/4 | $0.000460275 |
| Tencent HY 4.1 Flash, trace columns | 12/12 | 2/2 | 4/4 | $0.000642963 |
| Mistral 5 Nano, trace columns | 10/12 | 2/2 | 4/4 | $0.0002700225 |

Nano moved both Indigo dots one fret toward the nut. Mistral 5 Flash won the tie on cost. Two earlier Tencent requests with unsupported reasoning settings produced no answers and were excluded.

Flash also read Rose and Ink correctly. On Ink it told the player to start on A and stop before reaching low E. A downstroke from A moves away from low E. We changed only the tip instructions and checked the motion by hand.

| Downstroke | Pick gap | Direction |
| --- | --- | --- |
| Ink, original | Missing | Wrong for a downstroke |
| Ink, revised | Between 6 and 5 | 5 toward 1 |
| Fern, first run after revision | Between 5 and 4 | 4 toward 1 |

The revision kept 24/24 actions on the earlier drawings and got 6/6 on Fern, the only fresh test. Five calls cost $0.001144110 and got 5/5 starts and 10/10 printed fingers with no invented labels. Blurry photos and incomplete charts remain untested.

## Check a reading

[All responses and settings](readings.json) · [Run notes](../../graphs/fret-check.NOTE.txt)

Rescore those responses offline from the repository root.

```sh
python3 evidence/fret-check/score.py
```

To test a fresh Amber reading, the first command below spends NanoGPT balance. The second checks the six rows and starting string offline. Check the tip by hand.

```sh
nanoodle-py run graphs/fret-check.noodle-graph.json --input chart.image=@evidence/fret-check/amber.png --save-step surveyor --out ./out
python3 evidence/fret-check/score.py amber out/step-surveyor.txt
```
