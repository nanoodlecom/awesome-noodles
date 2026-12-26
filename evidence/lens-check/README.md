# Under the lens

Name the whole object for **two points**, or open the hint and play for **one**. Say your guess before opening the answer. The same little patch may turn up somewhere else.

## Round one

<img src="round-1-1.jpg" width="340" alt="Red fabric beside a teal seam and a sliver of orange thread">

<details>
<summary>Take a hint for one point</summary>

<img src="round-1-2.jpg" width="400" alt="An orange boat stitched on a patch beside a row of laces">

</details>

<details>
<summary>Reveal the object</summary>

<img src="round-1-3.jpg" width="460" alt="A single scarlet high-top sneaker on blue">

**A sneaker.** Can you find the exact corner of the patch you saw first?

</details>

## Round two

<img src="round-2-1.jpg" width="340" alt="Gold yarn, dark stitches and an orange point on teal cloth">

<details>
<summary>Take a hint for one point</summary>

<img src="round-2-2.jpg" width="400" alt="Braids of knit yarn arch over the embroidered patch">

</details>

<details>
<summary>Reveal the object</summary>

<img src="round-2-3.jpg" width="460" alt="A yellow cable-knit hat with a ribbed cuff and pom-pom">

**A winter hat.** Look just above the boat. Can you follow the top row of stitches from the first card?

</details>

## Round three

<img src="round-3-1.jpg" width="340" alt="Pale stitches in a rounded corner beside a fold of orange thread">

<details>
<summary>Take a hint for one point</summary>

<img src="round-3-2.jpg" width="400" alt="An orange boat on dark green canvas with a thin yellow stripe to the left">

</details>

<details>
<summary>Reveal the object</summary>

<img src="round-3-3.jpg" width="460" alt="A green canvas backpack with bright yellow zippers">

**A backpack.** Did you catch the sliver of yellow in the hint? Follow it up to the top of the little pocket.

</details>

## Host a round

Open the [recipe](../../recipes/lens-check.md). Change **Secret object** to a textured item that could carry a sewn patch. Try a denim jacket with brass buttons. For **Patch design**, try a tiny kite with a ribbon tail. Fill in both boxes. The host sees the full picture during generation. Show players only the numbered cards from the right side of the graph, one at a time.

The optional [offline player](play.html) keeps score and marks where the first detail came from. Open the HTML file in a browser and choose **Load my 3 cards**. Select the three editor downloads together. Their filenames start with `noodle-clue`, `noodle-hint` and `noodle-reveal`. The player also accepts the three files beginning with 1, 2 and 3 from a command-line run. The files stay on your device. For the three built-in rounds, keep all nine `round-*.jpg` files in the same folder as the player.

To make another version of the second round, set up [nanoodle-py](../../recipes/README.md#current-runners), then run this from the repository root. The first command uses model credit. The second checks the three pictures locally with Python and Pillow. For round three, substitute [pack.txt](pack.txt) for [hat.txt](hat.txt).

```sh
nanoodle-py run graphs/lens-check.noodle-graph.json \
  --input setting.text=@evidence/lens-check/hat.txt --out ./round
python -B evidence/lens-check/measure.py ./round/1_Detail.jpg ./round/2_Hint.jpg ./round/3_Reveal.jpg
```

## What changed

On 26 December 2026 I tried three descriptions of the same sneaker. The first view gave it away with a crossing of laces and a silver eyelet. Asking for a side view left the eyelets in plain sight. **Adding an embroidered patch** made a better opening clue. The paper boat landed off center, so the first card showed only a sliver of orange thread. You could recognize the boat and the shoe in the wider view.

I selected the third version for its visual progression and stronger texture, then changed only the object to a winter hat. The hat also showed part of the embroidery in the first card. The full motif appeared in the hint. The backpack showed a larger piece of the boat. All three pictures missed the target of centering it exactly.

I checked each full card by eye for one complete object on a plain background with no readable text or branding. All three shoes had red canvas, pale laces, metal eyelets and a pale rubber toe cap. The hat had golden yarn, cable knitting, a folded ribbed cuff and a pom-pom. The backpack had green canvas, yellow zippers and a top handle. Its smaller pocket sat at the left edge. I could not confirm its exact position on the front from this angle.

### Did the first clue keep the secret?

Mistral 5 Flash and Ling 3.3 Flash each saw one card at a time in fresh requests. They had no list of answers. I wanted two guesses on every card, with zero correct on the detail, at least one on the hint and both on the reveal. I counted the object name, so “shoe” and “sneaker” both scored. The [saved scores](scores.json) include the exact prompt, answers and accepted nouns.

| Photo | Detail | Hint | Reveal |
| --- | ---: | ---: | ---: |
| First sneaker | [2/2](plain-1.jpg) | [2/2](plain-2.jpg) | [2/2](plain-3.jpg) |
| Side view | [2/2](side-1.jpg) | [2/2](side-2.jpg) | [2/2](side-3.jpg) |
| Sneaker with patch | [0/2](round-1-1.jpg) | [2/2](round-1-2.jpg) | [2/2](round-1-3.jpg) |
| Winter hat | [0/1](round-2-1.jpg) | [2/2](round-2-2.jpg) | [2/2](round-2-3.jpg) |
| Backpack | [0/1](round-3-1.jpg) | [2/2](round-3-2.jpg) | [2/2](round-3-3.jpg) |

Both players spotted the sneaker immediately in the first two versions. On the patched detail, Mistral guessed “boxing glove” and Ling guessed “Jacket”. Both got the sneaker from the hint.

For the winter hat, Ling guessed “Felt garland” and Mistral gave no answer. Both got it on the hint. The missing reply left the hat test incomplete, so I tried one more object with the same camera and patch. Mistral called the backpack a “leather notebook” on the first card and Ling gave no answer.

Only the patched sneaker met the full target. The two new objects each had a missing first guess. In all three rounds both players solved the hint and the reveal. Each row covers one picture with two requests per card. A different picture or a human player could give a very different result.

I first paired Mistral with Tencent HY4.1 Flash. Tencent returned five empty guesses across the first two sets. Its one reply correctly identified the first sneaker on the reveal. I kept those results in the scores, then used Ling as the second player on all five sets. Empty guesses count as missing. All players used temperature 0 and low reasoning. Mistral and Tencent had a limit of 384 tokens and Ling had 1,024.

A host run used one square Muse Image 2 generation at **$0.01**. The five pictures cost $0.05 total. The 36 guessing requests, including blanks, cost $0.007968619 for a combined $0.057968619. Playing the saved rounds uses no model credit.

### Did the cards match?

The [graph](../../graphs/lens-check.noodle-graph.json) makes a single picture. Two local center crops take the middle eighth and the middle half of each dimension. The full picture is resized separately. I checked each close-up and hint against the corresponding region of its own reveal. After resizing both to 128 × 128, the mean absolute difference across RGB channels had to stay at or below 6 on a 0–255 scale.

| Object | Close-up error | Hint error | Brightness span | Contrasting neighbors |
| --- | ---: | ---: | ---: | ---: |
| First sneaker | 2.413 | 0.607 | 205 | 25.83% |
| Side view | 2.324 | 0.584 | 188 | 32.62% |
| Sneaker with patch | 2.671 | 0.651 | 63 | 40.16% |
| Winter hat | 2.626 | 0.798 | 146 | 30.05% |
| Backpack | 2.438 | 0.553 | 122 | 46.28% |

All ten crops passed. To flag blank clues I also checked the 160 × 160 grayscale detail. The 95th and 5th brightness percentiles had to differ by at least 45 levels. At least 4% of horizontally or vertically adjacent pixels had to differ by 12 or more. All five met both texture targets. Noise can pass those tests too.

### What happens if you crop a saved JPEG again?

I also tried each of the three saved reveal JPEGs in place of the original studio shot in the editor. This extra round of resizing and JPEG compression pushed the backpack close-up to **6.045**, just over the same limit of 6. The sneaker and hat were at 5.197 and 4.921. All three hints passed. For the sharpest clues, keep the first set of cards.

To repeat this extra check, connect a picture upload to **Narrow strip**, **Wide strip** and **3 Reveal** in place of **Studio photo**. Load one of the reveal JPEGs. Run just the resize steps in Chromium and pass the three new cards to the scorer in detail, hint, reveal order. The [scores](scores.json) list this extra test separately under `jpeg_replay`.

Run the [offline scorer](measure.py) with no arguments to check the original 15 pictures and recount the saved guesses without sending anything to a provider.

```sh
python -B evidence/lens-check/measure.py
```
