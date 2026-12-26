# Night Mail

A letter, a horse and a forest at midnight. Can you reach the red postbox in the fewest jumps?

Pick a landing square before looking at the answers. A knight jumps **two squares in one direction and one across**. It can fly over a tree. It can never land on one. The first square you choose can cost you the race.

| Pine Pass | Island Post | Lantern Hill |
| --- | --- | --- |
| ![Knight on A2, postbox F6, pines B4 and E4](pine.png) | ![Knight on F5, postbox B1, pines C3, D2 and E2](island.png) | ![Knight on B2, postbox E5, pines D3, F3 and C6](lantern.png) |
| Would you take C1? | What about E3? | Can you start at D1 and still tie? |

## Play for free

Open [play.html](play.html) on GitHub, choose **Download raw file**, then open the saved file in a browser. All three puzzles work offline.

- Tap a square or move focus with the arrow keys and press Enter. **Spot jumps** marks your legal options.
- Finish the delivery or select **Compare routes** after your first move. Switch between the shortest route with your opening and the fastest route overall. Gold dots show the landings.
- Choose **New route** to play a fresh board. Under **Check a Nanoodle reply or set a route**, you can also load a board you designed.
- Choose **Find a mistake** to try correcting a real model reply. Both routes look plausible. Which numbers need to change?

## Try the graph

Open the [recipe](../../recipes/knight-check.md). Set **Your first jump** to a square, for example `C1`. In **Delivery route**, keep the default or enter your own course. Columns A to F run left to right. Row 1 is at the bottom and row 6 is at the top. Give different start and finish squares and a space-separated list of blocks. Write `Blocked NONE` for an empty board.

One model call lists the possible openings and proposes two routes. **YOU** takes your first jump. **BEST** can start any way. The number before a route counts jumps, including the first one. **EXTRA** gives the cost of your choice in jumps. A blocked or impossible first jump should give **YOU ILLEGAL**. An unreachable finish should give **BEST NONE**.

To verify the result, open **Check a Nanoodle reply or set a route** on the board. Fill in the same two inputs, paste all four lines from **Compare both routes** and select **Check reply**. A passing reply displays the exact routes you pasted. The board and the Python checker are local tools written for this example. The graph generates text only.

## Reveal the saved answers

<details>
<summary>Pine Pass · A2 to F6 with C1 as the first jump</summary>

~~~text
OPEN C1 C3
YOU 5 A2 C1 D3 F4 D5 F6
BEST 3 A2 C3 D5 F6
EXTRA 2
~~~

F6 has only two possible approach squares. E4 has trees, so the last jump must come from D5. From C1 you cannot reach D5 in a single jump. Try C3 instead.

</details>

<details>
<summary>Island Post · F5 to B1 with E3 as the first jump</summary>

[Delivery route](island.txt) · [Your first jump](jump.txt)

~~~text
OPEN D4 D6 E3
YOU 4 F5 E3 C2 A3 B1
BEST 4 F5 E3 C2 A3 B1
EXTRA 0
~~~

Five squares make **four** jumps. The earlier Nano reply claimed three jumps and an extra cost of −1. The two correct values were 4 and 0.

</details>

<details>
<summary>Lantern Hill · B2 to E5 with D1 as the first jump</summary>

[Delivery route](lantern.txt) · [Your first jump](lantern-jump.txt)

~~~text
OPEN D1 C4 A4
YOU 4 B2 D1 E3 C4 E5
BEST 2 B2 C4 E5
EXTRA 2
~~~

Try jumping to C4 from the start. Which single jump finishes the route from there?

</details>

## What we measured

On 26 December 2026 we required all six checks to pass. We counted one point each for the exact list of legal openings, the legality of each of the two routes, the correct shortest jump count on each route and the correct penalty. The chosen route must honor the player's first jump. Tied shortest paths count. A route may return to its starting square.

| Course | Model | Score | Reported USD |
| --- | --- | ---: | ---: |
| Pine Pass | Mistral 5 Flash | 6/6 | 0.000326445 |
| Pine Pass | Mistral 5 Nano | 6/6 | 0.0002112225 |
| Island Post | Mistral 5 Nano | 4/6 | 0.0001702275 |
| Island Post | Mistral 5 Flash | 6/6 | 0.000236055 |
| Lantern Hill | Mistral 5 Flash | 6/6 | 0.000325755 |

Only the model changed within each comparison. Nano cost about 35% less on Pine Pass, so we tried it first on Island Post. The counting error turned Island Post into a second comparison. Flash passed both courses. We then chose Flash and tested it once on the new Lantern Hill route. These few results cannot establish how often a harder board will work.

[Original replies and scores](trials.json) · [Run notes](../../graphs/knight-check.NOTE.txt)

## Repeat the checks offline

From this directory, use Python 3.11 or newer. The first command checks the published scores. The second grades a new four-line answer to the default question.

~~~sh
python3 check.py
python3 check.py pine reply.txt
~~~

The Python checker builds a graph of legal jumps and searches back from the finish. The browser tries eight knight offsets and searches forward. To compare them on these courses and 200 generated ones, run the optional browser check in an environment with Playwright and Chromium installed.

~~~sh
python3 -m pip install playwright
python3 -m playwright install chromium
python3 verify_player.py
~~~
