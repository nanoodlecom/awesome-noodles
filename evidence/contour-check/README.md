# Twin Tides

**Grab two chests before the sea takes them.** At tide 2, pick any island taller than 2. At tide 3, pick a different island taller than 3. You need two dry landings to score. How much gold can you bring home?

[![Moth Bay game chart. Each island has colored contours and a coin label.](moth.png)](moth.png)

Match the center color to the height key, or count the colored bands from the beach inwards. The yellow sand counts. The gold star shows the value of the chest. An island floods when the tide reaches its height.

## Play for free

Download [play.html](play.html) and open it in a browser. The four maps and a random map maker are built in. Tap two islands in order, then **Count my gold**. Try the tide buttons to see what disappears. Move the sliders or choose **New map** to race again. Share a reef number and both tides with a friend. They can replay it under **Challenge a friend**.

| Map | Tides | Challenge |
| --- | --- | --- |
| [Moth Bay](moth.png) | 2 then 3 | Is the richest dry island the best first stop? |
| [Kite Shoals](kite.png) | 3 then 4 | Can you beat 130 coins? |
| [Glass Keys](glass.png) | 1 then 4 | Only one island lasts until the second turn. |
| [Kelp Gate](kelp.png) | 2 then 3 | Find two winning routes with the same haul. |

## Race a vision model

1. Pick your pair before running the [Nanoodle recipe](../../recipes/contour-check.md). Use a linked PNG above or **Save PNG** in the game.
2. Upload it to **Treasure map** and enter the two numbers in **Tides**, such as `1 then 2`. Run once. The rival uses one paid model call.
3. In the game, keep the same map and tide settings. Choose **Race the Nanoodle captain** and paste the first line. The game checks both routes and recounts the coins.

<details>
<summary>Reveal the Moth Bay result</summary>

~~~text
E then B = 111 coins
Arrr, E floods at tide 3 so we must grab it first and reversing this route sinks the plan!
A | height 2 | 90 coins
B | height 5 | 64 coins
C | height 1 | 78 coins
D | height 4 | 31 coins
E | height 3 | 47 coins
F | height 3 | 25 coins
~~~

Starting with B gives you 64 coins. E then floods, so the best second chest is D with 31. Take E first and you can still reach B, gaining 16 extra coins. Change the tides to 1 then 2 and A opens up. A then B brings home 154.

</details>

## What worked on 26 December 2026

I tried three prompts on Moth Bay and Kite Shoals with Mistral 5 Flash. I counted exact heights and coin labels against the drawn maps. A route scored only if both landings were dry, the islands differed and the arithmetic was correct. The offline scorer checked all 30 possible orders for each map. Either order counted when tied.

| Prompt | Heights | Coin labels | Best route and sum | Explained the order | Metered USD |
| --- | ---: | ---: | ---: | ---: | ---: |
| Direct | 12/12 | 12/12 | 2/2 | 0/2 | $0.000534480 |
| Added a route strategy | 12/12 | 12/12 | 2/2 | 0/2 | $0.000612330 |
| Asked about reversing the route | 12/12 | 12/12 | 2/2 | 2/2 | $0.000603720 |

The extra route strategy cost more and found the same 111 and 144 coins. The direct answers left a player guessing why the order mattered. For the last version I changed only the captain’s comment in the direct prompt. I checked each reply by hand for the island that would flood and the second tide number, or an explicit tie if both orders worked. The strategy reply mentioned E flooding but omitted the tide number.

After choosing the last prompt, I tried three more rounds. Earlier tides on Moth Bay changed the winning haul from 111 to 154. On two fresh maps the captain earned 137 of 137 coins at Glass Keys and 141 of 141 at Kelp Gate. The captain recognized that visiting B and C in either order wins at Kelp Gate.

The five calls with the chosen prompt cost $0.001350120 total. All nine calls together cost $0.002496930. The provider metered each call. I tried each setup once. All four charts use the same color key. On Glass Keys the captain said E floods at tide 4. That explains why you cannot land there on turn two, but its actual height is 3 and it would already flood at 3.

[Recorded replies and settings](readings.json) · [Run notes](../../graphs/contour-check.NOTE.txt)

## Check the results

From the repository root, rescore the saved replies offline with the Python standard library.

```sh
python3 evidence/contour-check/score.py
```

To check a new Moth Bay run, the first command below spends NanoGPT credit. The second command compares its answer with the board key offline.

```sh
nanoodle-py run graphs/contour-check.noodle-graph.json --input chart.image=@evidence/contour-check/moth.png --save-step surveyor --out ./out
python3 evidence/contour-check/score.py --chart moth --tides 2 3 --answer out/step-surveyor.txt
```

With Python Playwright and Chromium installed, `python3 -B evidence/contour-check/verify_play.py` checks all 1,200 possible route and tide combinations across the four maps, 120 summit colors before and after flooding, and a tap-through game.
