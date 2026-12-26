# Fireflies

Four gliders fly into an expanding ring in **Pinwheel**. In **Acorn**, four blinking lines surround a seven-cell drawing. How long will they stay in sync?

| [Pinwheel seed](pinwheel.lif) | [Acorn seed](acorn.lif) |
| --- | --- |
| ![Four pinwheeling gliders and a central ring spread into a symmetrical burst](pinwheel.gif) | ![An uneven central seed collides with the four blinking lines](acorn.gif) |

## Flip one cell

1. Open [player.html](player.html) on GitHub. Choose **Download raw file**, then open the saved file in a browser. Both scenes are built in. They play offline without a key.
2. Choose **Pinwheel**, press **Reset**, then tap the top middle cell of the little ring. The count drops from 28 to 27.
3. Drag to turn 62. You should have **11 live cells**. Press **Undo flip** and return to turn 62. Now there are **152**.

After the first step, lime cells survived a turn. Turquoise cells just appeared. Pause to step forward, or tap while playing to start a new swarm from that moment. The loop restarts at turn 0 after turn 64.

## Stage your own encounter

Open the [recipe](../../recipes/life-check.md), change **Describe a scene**, and run once. Copy the full text from **Copy this Life seed**, starting at `#Life 1.05`. Paste into the player and select **Play seed**. To change the arrangement directly, edit the stars in the text box. The player reads data only and has no network dependencies.

- The board runs from −12 to 12 in both directions. Positive x points right and positive y points down. Each `#P x y` marks a block's top left corner. Rows of stars and dots within a block have equal lengths.
- The model arranges the live cells. The local player advances all cells together, one turn at a time. Positions beyond the edges stay empty. Compare a block with your request before relying on its placement. A model can misplace a shape or return an unreadable seed.
- Try the [Acorn scene](acorn.txt) as a second input. Paste your own drawing with a slash between rows and explain which symbol means alive.

## Measured on 26 December 2026

The challenge was to place the center ring and one diagonal glider from [the default scene](../../graphs/life-check.noodle-graph.json), then position and rotate the other three gliders. For credit the seed had to match every requested cell and all 64 resulting boards had to match an independent implementation. Ties favored lower measured spend.

| Trial | Seed | Exact turns | Reported USD |
| --- | --- | ---: | ---: |
| Mistral 5 Flash, low effort | Exact | 64/64 | 0.000518685 |
| Tencent HY4.1 Flash, high effort | Empty reply | 0/64 | 0.000514795 |
| Mistral 5 Nano, low effort with placement hints | Exact | 64/64 | 0.0002890425 |
| Mistral 5 Nano on Acorn | Exact | 64/64 | 0.0001032075 |

Nano initially scored 0/64 because two rows ended with a space. Both readers now ignore spaces and tabs around each line. After rescoring every reply, Nano matched Flash for 44% less on this request. [Saved replies](trials.json) preserve the original spaces. The two seed files omit them. No cell was edited.

Each row represents one model call. The player computed all 64 turns from a single generated seed. We tried Acorn only after selecting Nano. These two successes give no estimate of how often a new scene will work.

An earlier Tencent request at low effort was rejected before returning a seed. Flash and Tencent used the graph’s system prompt without the passage from “To place odd-sized shapes” through “Keep the same bounding box phase.” See [run notes](../../graphs/life-check.NOTE.txt) for settings and limits.

## Recheck without paying

From this folder, run either check with Python 3.11 or newer. Pass a filename as a second argument to score a new reply to the same scene.

```sh
python3 check.py pinwheel
python3 check.py acorn
```

The checker counts neighbors outward from every live cell. The player counts inward from every board position. To compare their results at every cell in the browser, run the optional Playwright check in a virtual environment with Chromium installed.

```sh
python3 -m pip install playwright
python3 -m playwright install chromium
python3 verify_player.py
```
