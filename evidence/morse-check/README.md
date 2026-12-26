# Tap a Morse riddle

**[Open Lantern Post](player.html)** in a browser. On GitHub, choose **Download raw file** and open the saved HTML. It runs offline, has no sound and needs no key.

![The player shows the opening dash as a beam from a lighthouse. The answer stays hidden under the signal.](player.png)

1. Select **Riddle 1** and **Group 2**. Press **Play light**. Count a short flash, a long one, then two short ones.
2. Hold the yellow key or use Space to copy that rhythm. The player checks holds and rests individually. Try a slower beat if the timing is tight.
3. Switch to **Full signal**. Use **Show clue** or the Morse alphabet to guess the two words. Reveal the answer when you're ready.

## Bring a new riddle

In the [Nanoodle recipe](../../recipes/morse-check.md), enter one or two ordinary words with up to twelve letters in **Riddle answer**. One model call writes a clue, the signal and a timing guide. Copy the whole **Tap card** into **Paste card** in Lantern Post. The player checks the signal and rows before lighting the lamp.

For a two-person game without the player, show your partner the HINT and SEND lines. Keep the rest for yourself. Here is the first letter of the saved card.

```text
B -... ███·█·█·█ +3
```

Hold down for each `█` and lift for each `·`. Each symbol lasts one beat. A dot takes one held beat and a dash takes three. After the last mark, wait the indicated number of beats. Use `+3` between letters, `+7` at the slash between words and `+0` to stop. The seven beats replace the usual three. These are the [International Morse timings in ITU-R M.1677-1, Annex 1, Part I](https://www.itu.int/rec/R-REC-M.1677-1-200910-I/en).

<details>
<summary>Open the full answer cards</summary>

[Blue Balloon](blue-balloon.txt) · [Backpack](backpack.txt)

Blue Balloon has 34 marks in 119 beats. At 240 milliseconds per beat, it takes 28.56 seconds. Backpack has 26 marks in 91 beats. The same pace takes 21.84 seconds.

</details>

## What changed on 26 December 2026

We required the signal to match every letter in order, including repeats and the word divider. Each sender row had to match its letter, marks, held beats, released beats and following rest. The clue had to fit in 14 words and leave out the answer words. We reviewed the meaning of each clue separately.

| Answer | Model and prompt | Correct letters sent | Correct rows with timing | Full signal | Reported USD |
| --- | --- | ---: | ---: | --- | ---: |
| Blue Balloon | Mistral 5 Flash, direct | 11/11 | 11/11 | 119 beats | 0.00021813 |
| Blue Balloon | Mistral 5 Nano, same prompt | 11/11 | 11/11 | 119 beats | 0.000131115 |
| Blue Balloon | Nano, more specific clue request | 0/11 | 0/11 | Empty | 0.0002083275 |
| Backpack, held out | Mistral 5 Flash, direct | 8/8 | 8/8 | 91 beats | 0.000193725 |

The direct Nano card cost about 40% less. Its clue about a child riding through the clouds suggested a hot-air balloon. We preferred Flash's sky color and bobbing string for a party balloon. Asking Nano for a more concrete first-person riddle left the model response empty. Only the playing instructions came out of the final step. We counted that as a failure.

We chose the direct Flash prompt before trying **Backpack**. The repeated C and K kept their marks in both halves of the word. The four runs cost $0.0007512975 in total. These are single attempts, so check each new answer. [All four outputs, settings, scores and costs](trials.json) are saved here.

## Verify the results

Run these commands from this folder with Python 3. They need no network or model calls.

```sh
python3 score.py
python3 score.py "Blue Balloon" blue-balloon.txt
```

[The scorer](score.py) builds its answer key from Morse letters ordered by length and dot before dash. It checks the clue length and obvious word leaks. Only a person can tell whether the clue is useful.

The optional [browser check](check_player.py) uses Playwright for Python and Chromium. Run `python3 check_player.py` with those installed. It advances a simulated clock one beat at a time and checks the lamp at three speeds across all 26 letters and the saved cards. It also tests a bad letter, a bad rest and deliberate tapping errors. Real devices can show frames late. For practice, the player accepts timing differences up to 0.7 beat or 35% of the target interval, whichever is larger.
