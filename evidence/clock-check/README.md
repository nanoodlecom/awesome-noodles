# Can you catch the train?

It takes **16 minutes** to walk to the platform. How early or late will you be?

| Now | Departure |
| --- | --- |
| [![Blue clock, current time](gold-now.png)](gold-now.png) | [![Green clock, departure](gold-train.png)](gold-train.png) |

<details>
<summary>Check the first ticket</summary>

The first long hand is two ticks past 9. That makes 47 minutes. The short hand is still a little left of 12, so the time is **11:47**. Count 13 minutes to 12, then 5 more to **12:05**. The train leaves in 18 minutes. You have **2 minutes to spare**. A 20-minute walk would put you **2 minutes late**.

</details>

## Play another round

| Ticket | Now | Departure | Walk |
| --- | --- | --- | ---: |
| Mint, with most numbers missing | [![Mint clock, current time](mint-now.png)](mint-now.png) | [![Mint clock, departure](mint-train.png)](mint-train.png) | 34 min |
| Cherry, with two hands close together | [![Cherry clock, current time](cherry-now.png)](cherry-now.png) | [![Cherry clock, departure](cherry-train.png)](cherry-train.png) | 25 min |

<details>
<summary>Check Mint and Cherry</summary>

**Mint** gives you 30 minutes from 3:05 to 3:35. You arrive 4 minutes late.

**Cherry** gives you 25 minutes from 8:17 to 8:42. You arrive exactly on time. On the second dial the long hand is two ticks past 8. The short hand is closer to 9.

</details>

Download [practice.html](practice.html) and open it in a browser for unlimited rounds without a key. Try **Fewer numbers** or change the walk. **New pair** picks different times. **Save PNG** under each clock gives you two pictures to try in the [recipe](../../recipes/clock-check.md).

## Race the model

Upload the first picture to **Now** and the second to **Departure**. Give **Walk minutes** a whole number. Use clear upright analog dials with two hands and a train leaving 1 to 59 minutes later. Crop out anything private. Check each reading against the picture before trusting the margin. These puzzles use illustrations. Real photographs, glare and second hands are untested.

With the Python runner configured, this command from the repository root spends NanoGPT credit.

```sh
nanoodle-py run graphs/clock-check.noodle-graph.json \
  --input now.image=@evidence/clock-check/gold-now.png \
  --input train.image=@evidence/clock-check/gold-train.png \
  --save-step surveyor --out ./out
```

To try Mint instead, replace both occurrences of `gold` with `mint` and add `--input ask.text=34`.

## What worked on 26 December 2026

The answer key came from the hand angles used to draw each picture. We required both clock readings, the time between them, the walk and the arrival margin to match exactly. We also checked the visual clue by eye.

We compared four versions using the same Gold clocks and 16-minute walk. Each model saw the pictures and the walk without the answer key. Mistral 5 Flash got the full problem right with all three prompts. The version that requested a tick count gave the useful clue “2 ticks past the 9” but also used the confusing phrase “45-minute five-minute mark.” Tencent HY 4.1 Flash returned an empty answer, so it scored zero correct faces.

We kept **Mistral 5 Flash with the direct prompt**. On this puzzle it cost 27% less than the hand-tracing prompt and gave the same two times. Here is its first reply.

```text
Now 11:47
Train 12:05
Gap 18 min
Walk 16 min
Early by 2 min
The first clock’s red minute hand points between the 9 and the 10.
```

| Model and prompt | Ticket and walk | Times exact | Errors in minutes, now / train | Model result | Check | Metered USD |
| --- | --- | --- | --- | --- | --- | ---: |
| Mistral, direct | Gold · 16 min | 2/2 | 0 / 0 | Early by 2 min | Pass | $0.000282450 |
| Mistral, trace the hands | Gold · 16 min | 2/2 | 0 / 0 | Early by 2 min | Pass | $0.000389205 |
| Tencent, direct | Gold · 16 min | 0/2 | — / — | No answer | Miss | $0.000290455 |
| Mistral, request tick counts | Gold · 16 min | 2/2 | 0 / 0 | Early by 2 min | Pass | $0.000349080 |
| Mistral, direct | Gold · 20 min | 2/2 | 0 / 0 | Late by 2 min | Pass | $0.000283350 |
| Mistral, request tick counts | Gold · 20 min | 2/2 | 0 / 0 | Incomplete | Miss | $0.000671880 |
| Mistral, direct | Mint · 34 min | 2/2 | 0 / 0 | Late by 4 min | Pass | $0.000203250 |
| Mistral, direct | Cherry · 25 min | 2/2 | 0 / 0 | Exactly on time | Pass | $0.000644550 |

The 20-minute walk tests a change of plan on the original clocks. The direct prompt correctly flipped from two minutes early to two minutes late. The prompt asking for a tick count still read both faces correctly but stopped at “Walk” before giving a margin.

We chose the direct prompt before trying Mint and Cherry. It read all four fresh faces exactly, with zero minutes of error and zero implied angular error on both hands. It put the player four minutes late on Mint and exactly on time on Cherry. Its Mint clue referred to “the 1” where only a tick was printed. Across the three pairs, all six distinct faces were read correctly. These few drawings share a style, so they give little evidence about other clocks.

All calls used temperature 0 and a limit of 1,800 output tokens. Mistral used low reasoning effort. Tencent used its default. The Python runner reported a total of $0.003114220 across 8 calls. Each row is one attempt. Repeated readings of Gold use the same two images.

## Recheck the measurements

[Recorded replies and settings](readings.json) · [Scoring script](score.py) · [Graph](../../graphs/clock-check.noodle-graph.json)

Run these commands from this folder with Python 3.11 or newer. The first checks the recorded results offline. The second scores a new reply from the example command above.

```sh
python3 score.py
python3 score.py gold ../../out/step-surveyor.txt
```

Add `--pixels` with Pillow installed to verify the six original pictures. The script measures the direction of dark and red pixels near each hand tip. This check uses the colors and geometry of these drawings. Each tip was within 0.05° of its target.

For a readable answer, the score records the shorter distance around the 720-minute dial. It also checks the hour number and reports both hand errors **implied by the answer**. Each minute of dial error moves the short hand 0.5°. Each minute of difference around the 60-minute scale moves the long hand 6°. Missing readings count as misses with no numeric error.
