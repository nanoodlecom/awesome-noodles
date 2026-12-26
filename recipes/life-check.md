# Stage a collision in Conway’s Life

Describe a starting pattern, then paste the generated seed into an offline player to watch it evolve for 64 turns.

[Try without a key](https://nanoodle.com/examples/library/play/life-check/) · [Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA21WTW8bNxD9KwPmENtYrSV_BI1uqRsUQVPbqF0gQdMDtZzVEuZyNpxZSZtAQI8551L09_Sf5JcUw5VjOc2N0g45M-_Ne-RHszLzWWEiOWQz_-Oj8c7MTTUzhZGhQ11T22IUU5iNmZ8-K8xg5mfTwtQeg2Mz_2gEN2Lm5kbsEsFCRSF49hTBR7iguLbDl7_-YXjta3wX38WfkKvkFxrKYpP4uITOimCKBUiDETrLgrqEJUZMVtABIzrwUQhsBKrr4CNCF-yACYRgbaVqwAvgisIKoaYEz85A-hS51Kw3mgrWXhrYL6DCiCW8ivBijUwtwiWRC8gFUIcRcOUdxgqPg69xUjVY3R2PSctG2gA2ur1qtcYSrhMyw3WwQ_5j19NvyCgl3Ah2UFOfdqXBS1s1sAzeYQJuqA8OuPG1AEWECkMAioAaZDeeS7MtzNrMT5WBaFsccU8CDSY022JHIKMorg8sZo4eU_g9Dn-1dwpL5-O6QQwlXGAUTGChoRBoDaf__n0K_L63CcEKHEyL6WEJ170omNRLg5blvp8qb0aXI798-vys-PLp8_PDEl44B14YpEmIoKcJpokiAhV1Hhlsoj66jColv_SxgERi87AsSJr8pSP2ooNmd6Hc2A5HtMS3WMJrtCsEXGEapNG9GBgB206G70H57WSYwrD_gHsIzX6Ybr-i7HzCSig9wBxCO6J89nyEeTZ7BHNLDoOZm9azJBusP96tJueTaCNpwoEFWzM3twqHdtUzpqc8VjRKQGdjVNZThp9ti0B11tduBK966XqBq8vXb1UjPo4fZ-X0_F5q4KzYEn7EpY-jLJ48xKh2hYHWEbLOdvhGeHL5v2-qtEiptWFXEqQ-IJfwO2MulBK0lBCeXMMGBlgEqu64GFmq81Shg8WQT1U8bVz2wSZItGbt6yinCH411lHmnyOFo3ryiQ_DwB1WvtYhUvCEOghYS9ZSAT3rFPgouMQEm3yi6rSzo80sBuW-s9WY7MXNxatX0PrY89goLq1oJbFvF5i4hNsGYUE2Od0VGSazE_Wj2clj3cIb8LFKaBkZkl82UsDbvb8creNXtWndNiUbl6jWCxFtgg-YCPoY1Fzue1Wd4NeG3f28kzRZfSHwPVBKhh5b-8QCXWM5z8x3RHtQHpVwDGV5BMdwdHR0CAuslb9sWMpmHXynnZPOVoVAzk1UJm7UHxfA_UKSrQQaG-qcd-2dNBnSBsfus8DR5c4LqBO1OTDh-x5ZqRjdo4SrqJeKcrz2_I1bHGyKQQusqEWGg8lQbA5LyMrJ2I-GsBggoXWZeWG9oPo2svqIaFbSIdkrQcelJZZd4IhZCb8gdqPLqOAWWv7oRpsRzxIuCXa3JRdQ673BBVTksAAOlpt8rSTwkSX1VSawhNuEVsZzs8AtZ2kCxTCU6izYdnoH9gnNfFrOCqMjQ9HH5cu6pqS2HWhtCtPazS3dYWQzPzmbTnf2dv5gbxfUDSCN5wev2He4e-eZnZ5vt38WJvh4t_coCPooUJA0Vh8Mj-6Zbqwku-S2MEJ7UXs-uQvrErWdmJwm6umnJ5rPjU-Llce1bu9sfGPmJ9NCV2_HFVc2ZCCen2y3_wFYTpN3vwgAAA) · [Graph JSON](../graphs/life-check.noodle-graph.json) · [Samples and scores](../evidence/life-check/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Describe a scene** on the canvas or use the magnifier beside its name in **Outline**. Replace the center square with a horizontal line of three live cells. Keep the four gliders in place.
2. This workflow has 1 model step. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. In Awesome Noodles, open evidence/life-check/player.html and paste the seed. Press Play seed, then Reset. Step four turns. Each glider should shift one cell on each axis.

Download the player once and open the file in a browser. Each run produces a plain text seed. The player applies the rules offline.

## Check the result

The pinwheel opened with 28 live cells. By turn 62 it had 152. Switching off just one cell at the start left only 11 at the same turn. [Run notes](../graphs/life-check.NOTE.txt#L6)

In the saved player, choose Pinwheel, press Reset and tap the top middle cell of the small ring. Slide to turn 62 and check the count. Undo the flip and compare the same turn.

## Inputs

An ellipsis marks a shortened sample. In **Outline**, expand the input and choose **Read text** for the full prompt.

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Describe a scene | Make a pinwheel. Center a hollow 3×3 square at (0,0). Put a southeast glider centered at (−6,−9). Add its… | `setting.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 2 steps. The next table lists the same connections.](maps/life-check.svg)

</details>

<details>
<summary>How the 2 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Describe a scene | Supply text | — |
| 2. Copy this Life seed | Write a response | Describe a scene |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 2. Copy this Life seed | `mistralai/mistral-5-nano` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_life.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_life.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/life-check.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/life-check.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves the selected results without repeating the model calls.

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named file. Replace the center square with a horizontal line of three live cells. Keep the four gliders in place.

**Describe a scene** → `input.txt`

~~~text
Make a pinwheel. Center a hollow 3×3 square at (0,0). Put a southeast glider centered at (−6,−9). Add its three quarter-turn copies around the origin, rotating both the position and the shape each time. Leave everything else empty.
~~~

Add this option before `--out` in one command below.

`--input setting.text=@input.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/life-check.noodle-graph.json \
  --save-step director \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/life-check.noodle-graph.json \
  --save-step director \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths and final text. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 2. Copy this Life seed | Read in the terminal · `step-director.txt` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
