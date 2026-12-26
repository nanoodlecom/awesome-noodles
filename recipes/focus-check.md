# Pull focus between two characters

Make a two-frame storyboard that shifts attention from a nearby character on the left to one farther back on the right.

[Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA9VX32_cNgz-Vwg9u14vadLmntZlzVbsR4clAzase-DJtK2eLLkSfRevyP8-UPL1nN41G4puwJ5sWBL5kfw-Un6nNmq5KJTzFUW1_P2dMpVaKr1QheKxJ3n3XUeOVaFu1fLJ40KN-bFVy1N5Ouxk2zVjYGgpkCpUbchWUS3fKaZbVkv102At1F4PEVbEWyIHvPWgWwyomUJ87V67H3BNgLLwqA7YEUT2YVx5DBVwiwyxNTVHQGZybLyDOvgOEBxhWI17a-AdcEtgqWZgD94R1Bi4pQAr1OvdejBNy6W4zui3hlu41uSohEvf9Rgo7aORIhgHK88tJGixhJudg73b2PrBVmC9X0NsMfQTFN8DumrvMgFakfXbEi5b0uscniOTIHZ-Q1Wp7u6KqRyRmI1r9jVJWZ0X5PTiSEUkkGPFeA4tuqrDioBNRdB7bwUnQue9s4YFKaaAGBsq4UfCkGItpDzGjRA1BkuSMVcNPeiAq5y92MoyCQQL2uI2FrCykvPGYow5lZIMhFWQD2saS7jCkDMjDrpBt2AxNBSAh_B28CYKUgdes--HmD2RawJuqAI9BGtcAxi6bHqVkzyStX6bPfZEQYgDhjNppBZb4glb8HodS7g2dkMBbDreWOM4Sl4iG2thKxkp4TlURH0quvZoE5-q4Pt5vTR2FPCBcj09PyzXZToElQmkhdzHKxeNayyBNo46ZKOhbz37JmDfgq-BWxOhM84gD4EgCgUkbBqFrBuyOXcS_V57JdykiIXZxjUSo7ZS8gZ7OazJJTJQjwGZYjp-X74lvEDdzqRQG2sjGEng1kGLts7wSETCJVxmm9ySCRMpsizeDhhkJQsm0PsvcWdgaypui2RziyNU4kC-J2GW8JWIdI8MRMT1YO0oCk4tqIRfIuUy5paU-XTLgTqyI-hgYp9AFWAcB6ORCTqpv0ELUoshTDTOiaKqoZiJVQfvUtMRYpTwtelgcNoOzBSoSl-b4AdXFeA8bIMRZYMPsPKhkkzOePTm8Z5Db7xxE4fOM4nOpi58cron0VXqmynNB-qP1Kulkm43c9GjSb198mI6bCi7eXox9fojXH0VTGMc2iNeOl-RVUvVEeMX3RDpUbL56EQVKpo_5fTifHmhCrXBYFCYHuXbDFNK4TH1vId0dtjsfM006-oQTXW0-Unpv3wpkBaAmcp0i5pzKCU873s7AkLk4KUwPRuNFirKVKG6Js2AOvg4nXZsAsHPL7_59iaRUkij7VBJXRNfW28JKhMZ3WxaFEkdmWW76RCHkLghRxOeMJZwMwQHaG3aURGjsfcGmHDUw4bCCNFLjzZOnBknQbXY00Tw1FIFh05SWvk1tSV8JzKYxSGz9HCSfv_i6gZYWmWaa9mg4K-No70ijGPUXMJ150WFHNBFkyb1PGFdzyN0pqoslfDK2TS5XZN5Oyl0DysVZ2pNRe7N6a33cdJg77OTe9oRoT3EocXJ2ZGRuWdRGu3_NYlSmj_OodoHys3j89IoxfpZWXTA9p2rLJP_FZNEEXsmUWUmJi1S4z1-G043pgTgE5tjH3zXC9XmfdHcPojj2ZFL4NW_gKNHE-79H6S0TWNjcf5sGk8nR9Ak-k_n93Asjn4QJ35DstKgTKqFoNnPS7VUFYa1urv7o1DWuPXsf8XK_4qMX7Em_zL3Ls29D7zrAXeFYj_blUbstAFnMdqTQ4vvr3X_1OBqbvD00OB871Fju-k87ZmKMTP65NDoB2fyRP_Q8MTp-3v2Zs8Oze6G8kNw71s9RHv-iWgz8T8G9umh1an5P4T1ns1DqM8OjR7N2WHBHsrrxZG8Hont742eZBk4MbtYiB7k5XGhNoa2crRH96taigR7dL_lt6jRklo-Lp-c3939BefuycP6DwAA) · [Graph JSON](../graphs/focus-check.noodle-graph.json) · [Samples and scores](../evidence/focus-check/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Scene** on the canvas or use the magnifier beside its name in **Outline**. Try a yellow knitted mouse near the camera on the left and a purple crocheted owl watching from farther back on the right. Leave a gap between them.
2. This workflow has 3 model steps. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Compare the eyes in both frames. The left character should look sharper on top and the right one below. Check that neither moved.

## Check the result

The crab’s brass key came into focus in the top frame. The bottom frame revealed engravings around the octopus’s yellow eyes. A shell at the lower left stayed unusually sharp even when the crab blurred. [Run notes](../graphs/focus-check.NOTE.txt#L6)

Cover the bottom frame first. Can you trace the curls on the octopus’s head? Uncover it and look again, then compare the two holes in the crab’s key.

## Inputs

An ellipsis marks a shortened sample. In **Outline**, expand the input and choose **Read text** for the full prompt.

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Scene | A handmade tide pool on a moonlit theater stage. Near left, a tiny scarlet windup crab with shiny enamel… | `setting.text` |
| Camera direction | A single cinematic photograph of this miniature scene at eye level with the characters. Tight framing. A… | `camera.text` |
| Soften the right side | Use @Image1 as the exact scene. Apply a strong optical defocus effect across the entire RIGHT half,… | `front.text` |
| Soften the left side | Use @Image1 as the exact scene. Apply a strong optical defocus effect across the entire LEFT half, including… | `back.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 9 steps. The next table lists the same connections.](maps/focus-check.svg)

</details>

<details>
<summary>How the 9 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source. **Join text** takes the inputs in the order shown. Its separator can include instructions.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Scene | Supply text | — |
| 2. Camera direction | Supply text | — |
| 3. Soften the right side | Supply text | — |
| 4. Soften the left side | Supply text | — |
| 5. Frame the scene | Join text | Scene<br>Camera direction |
| 6. Original scene | Make a picture | Frame the scene |
| 7. Near focus | Edit a picture | Original scene<br>Soften the right side |
| 8. Far focus | Edit a picture | Original scene<br>Soften the left side |
| 9. Focus pair | Arrange pictures | Near focus<br>Far focus |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 6. Original scene | `meta/muse-image-2` |
| 7. Near focus | `meta/muse-image-2` |
| 8. Far focus | `meta/muse-image-2` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_focus.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_focus.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/focus-check.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/focus-check.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves the selected results without repeating the model calls.

The JavaScript runner can need FFmpeg and ffprobe for local image steps. Python uses Pillow. Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named file. Try a yellow knitted mouse near the camera on the left and a purple crocheted owl watching from farther back on the right. Leave a gap between them.

**Scene** → `input.txt`

~~~text
A handmade tide pool on a moonlit theater stage. Near left, a tiny scarlet windup crab with shiny enamel claws, black glass eyes and a brass key. Far right, a much larger turquoise tin octopus with engraved curling arms and bright yellow eyes peers at it from the wet black rocks. Silver light glints on still water. A deep charcoal backdrop.
~~~

Add this option before `--out` in one command below.

`--input setting.text=@input.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/focus-check.noodle-graph.json \
  --save-step paint --save-step near \
  --save-step fix \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/focus-check.noodle-graph.json \
  --save-step paint --save-step near \
  --save-step fix \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 6. Original scene | Picture · `step-paint` |
| 7. Near focus | Picture · `step-near` |
| 8. Far focus | Picture · `step-fix` |
| 9. Focus pair | Picture · `Focus_pair` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
