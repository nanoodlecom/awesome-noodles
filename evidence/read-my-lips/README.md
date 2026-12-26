# Read my lips

[Download the two-round game](play.html) using **Download raw file** on GitHub. Open the saved HTML in a browser. Watch four beats, tap the matching mouths in order, then reveal both scores. You play against saved Mistral 5 Flash guesses. Everything runs offline, including replays.

## Play here

Read each strip from left to right. Give yourself a point for each correct position. A shape can repeat. Write down both guesses before opening the answer key below.

| Shape | Orbit | Reef |
| --- | --- | --- |
| Lips together | M | SAGE |
| Large open mouth with tongue | AH | CHILI |
| Toothy grin | EE | PEAR |
| Small round pucker | OO | PLUM |

**[Orbit](orbit.mp4)** uses the default labels.

![Four silent poses by an astronaut](orbit.webp)

**[Reef](reef.mp4)** uses [different code words](reef.txt).

![Four silent poses by a sea creature](reef.webp)

<details>
<summary>Reveal both passwords and the model’s guesses</summary>

| Round | Animation key | Mistral 5 Flash | Correct |
| --- | --- | --- | --- |
| Orbit | OO M AH EE | OO M AH EE | 4/4 |
| Reef | PEAR CHILI PEAR PLUM | PEAR CHILI PEAR PLUM | 4/4 |

A perfect game ties the saved opponent. Try a new sequence to challenge it again.

</details>

## Bring your own password

Use the [recipe](../../recipes/read-my-lips.md) to play against a fresh model run. Have a friend hold each pose for one second from the start of a four-second H.264 MP4. Load it in **Silent clip**. Edit **Code words** if you renamed the shapes. Keep the answer off the canvas. Guess, then run. Check **Catch each beat** if the timing seems off.

Only use footage everyone agreed to share. The model receives the legend and four stills captured at 0.5, 1.5, 2.5 and 3.5 seconds. Audio stays local. A fresh run can spend NanoGPT credit.

To draw your own round, use [make_clip.py](make_clip.py) with CairoSVG, Cairo and FFmpeg with libx264. Run this from the repository root and give the MP4 to the other player. Use `X` to cover the mouth on a beat.

```sh
python3 evidence/read-my-lips/make_clip.py mystery.mp4 --host reef --beats M OO AH M
```

<details>
<summary>See the four live trials, scoring rule and replay commands</summary>

On 2026-12-26 we changed just the vision model for Orbit. We required four exact, ordered labels on the first line and checked all four written clues by eye. With both models at 4/4 and the clues correct, the lower metered cost broke the tie. Mistral cost 40.4% less on this one comparison. We kept it fixed for Reef’s new character, repeated cue and shuffled legend, then tried [Eclipse](eclipse.mp4) with every mouth covered.

| Clip | Model | Result | Metered USD |
| --- | --- | --- | ---: |
| Orbit | Kimi K3.2 Flash | 4/4 labels | 0.000310500 |
| Orbit | Mistral 5 Flash | 4/4 labels | 0.000185175 |
| Reef | Mistral 5 Flash | 4/4 labels | 0.000202995 |
| Eclipse | Mistral 5 Flash | 4/4 passes | 0.000197775 |

The [scorer](score.py) compares [the replies](trials.json) with the poses used to draw the clips. A wrong number of labels earns zero. A question mark earns a point only on a covered beat. Two animated rounds and one control tell us little about human faces. This game cannot transcribe a conversation.

Check the clip hashes and scores offline with Python, or grade your own guesses.

```sh
python3 evidence/read-my-lips/score.py
python3 evidence/read-my-lips/score.py orbit AH M OO EE
```

To try Reef with your NanoGPT account, run the following from the repository root with `nanoodle-py`, FFmpeg and ffprobe installed. This makes a paid call.

```sh
nanoodle-py run graphs/read-my-lips.noodle-graph.json \
  --input clip.video=@evidence/read-my-lips/reef.mp4 \
  --input ask.text=@evidence/read-my-lips/reef.txt \
  --save-step frames --out reef-result
```

</details>
