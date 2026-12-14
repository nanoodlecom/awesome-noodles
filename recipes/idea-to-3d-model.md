# Turn an idea into a 3D model

Describe an object, draw a reference and turn it into a downloadable 3D model.

[Open in Nanoodle](https://nanoodle.com/#library=idea-to-3d-model) · [Graph JSON](../graphs/idea-to-3d-model.noodle-graph.json) · [Portable link](https://nanoodle.com/#g=H4sIAAAAAAAAA5VWwW7bRhD9lcFe2gJLWZJVx-Ctid2ihVsDtXso6iIYkSNyo-UOu7u0zAS69gP6if2SYpa0xEROgN6k5eybmTdvHvlBPap8oZXjkoLK__igTKlyVWTGRXJRaRX7luSEm2Y4eFL5aq5Vr_LLuVY7lZ8v51ptDNkyqPyDivQUVa7uO-8AHZiSEIyLDAjnV9BwSfbBPbgrCoU3a5IYXr-jImooPe4AwdOGPLlCnpUQBcjEZ4ySd84ylri2dACcCeJdRB9hZ2INtwkw5Z7BG25a9ASxpgl0igv0SB4toKssBeBNChog4YZ5Cxv20JgQjKugRR_DTGlVsGWvctWTtbxTe60cNsLSUEJNntRej1xKEUceEztTElevJiyOMJPy1QvUfgdF3bltDzvjyqxrIXIPoVs36I0bO0NYewwBWvImFNyShlh7IvDcuRJa9rFmS0EDQojetFRCRGOh9dySteQT-QhrUx3ybKkHdhC51dCiSKSESIm_EgpP2MzU_tB4wa6gNmY7byL5IwXWNiMDFwMFy8WEgmDeU2o29CFSo_LFcn4k-M2ACWVSTxsNu48YSqNTuXqfoTmrbJN9OzvPNhZDrbTyhIGdcdX1ZsNemJTpadXg0z1vyQWVq9V8rvQht_qdO0j1J2Hc_fb6p-s390kIIhaRd4MVCWlNG5NYROWZJyx7GAkAT64kLxduf7kexQ4bz00C7QL5r8Ko1cNWsLN9ejyE58BJqRaCsTV3FOOwHTIu9sJD0EBY1PBogpHdkCI1NBjJG7RBQ1Jt0BCahNP5DRYEJcnYwwx-xi2B7EM_9BfYmnKYLDtHhQz7a8ewsYwxrYOhQgTkGGJtHOyMH_9WVqTXcwcFOggk7HnuqvqbGVwxOI4gZmLYwRqLbZU0qcGaqhZkDQU25FFDS9xa0sAeRPsz-B4bY_ts4w250vYzWM0hMryaw459GTSwS51j5bGtNbQWjVQgblZQmMFtF9suHumdCGmq3RB7S1_Y2leXp1t7mPs4b99ZCi_t750Ru3kWwvnVJ0LRqbCdrOdBLJ21PRgHG4_NMPhCevJUDuveoK-Mk-UcNFLKJNLCZ3916CN5EZyL8GhoN2gvJLptD7jmR9IQeBNl_g5C7ErDwziOFGJjKYThNKs89h_NTqY-WEuoseRdOhFxjgKhp5h-cKxlFVJbYcr4u2xYoiPp79i4gfTLy9ErVwPry9X8xBEOt490B2pVrh4e3MODO_WlY6K0w0OmxXI5pDq_GAc8n3rSmCR_wZHQxxedqKGIZ00XKEtpzoSJLHL2nFSwVa4W-UJp9YjeYFpmOZrU3FBysLHghH1ejiVfjCWP5Kwm5Nz_en1z8-PdbAn__v0P_HDz-sUSd_hIoSUqxTSjJ2tNyJZnqUIpNWV6bl2JYcrF2zYmFE-BbZecOFeL-XIlddJT7Dy9fW5uPEVfUXwrtvO24M5F-YSYz4XMgE1rJZSe0q9wVqG8hPoz8cWhiCylPRvezpVdq_3-T62scdvJl4sVGkXfUpp81RzfwO3g-WkJ91pFnoScvKvG4LHr4yDs8hT_c5dfzDTR-RiGU_jzU_hnL_p_qOsp6uoU9fTGl4j5EiPffpaR461B7Z-Cj6r-OEaG6gT5UoZbqvxi_x_WRylCpgoAAA) · [Saved result](https://nanoodle.com/guide/examples/idea-to-3d-model) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Object idea** on the canvas or use the magnifier beside its name in **Outline**. Name a single object, its material and one feature that should survive the conversion.
2. This workflow has 3 model steps. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Compare the reference with several angles of the model. Look for missing parts.

## Check the result

The toy submarine kept its brass periscope and striped tail. Thin details such as the key and propeller looked less distinct from some angles. The far side had a simpler stripe. [Run notes](../graphs/idea-to-3d-model.NOTE.txt#L8)

Set the model beside its reference. Rotate it halfway around. Which details on the second side could you have predicted from the drawing? Turn it end on to check the propeller.

## Inputs

An ellipsis marks a shortened sample. In **Outline**, expand the input and choose **Read text** for the full prompt.

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Object idea | A chunky wind-up toy submarine with a brass periscope, three round portholes, a striped tail propeller and a… | `idea.text` |
| 3D-ready render rules | Single object 3D concept render, the whole object fully in frame and centered with margin on all sides,… | `style.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 6 steps. The next table lists the same connections.](maps/idea-to-3d-model.svg)

</details>

<details>
<summary>How the 6 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source. **Join text** takes the inputs in the order shown. Its separator can include instructions.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Object idea | Supply text | — |
| 2. 3D-ready render rules | Supply text | — |
| 3. Concept description | Write a response | Object idea |
| 4. Concept prompt | Join text | Concept description<br>3D-ready render rules |
| 5. Concept art | Make a picture | Concept prompt |
| 6. TRELLIS.2 → GLB | Build a 3D model | Concept art |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 3. Concept description | `z-ai/glm-5.3-flash` |
| 5. Concept art | `meta/muse-image/text-to-image` |
| 6. TRELLIS.2 → GLB | `wavespeed-ai/trellis-2/image-to-3d` |

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/idea-to-3d-model.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/idea-to-3d-model.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves earlier results without repeating the model calls.

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named file. Name a single object, its material and one feature that should survive the conversion.

**Object idea** → `input.txt`

~~~text
A chunky wind-up toy submarine with a brass periscope, three round portholes, a striped tail propeller and a big wind-up key on top, painted teal and cream.
~~~

Add this option before `--out` in one command below.

`--input idea.text=@input.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/idea-to-3d-model.noodle-graph.json \
  --save-step concept \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/idea-to-3d-model.noodle-graph.json \
  --save-step concept \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 5. Concept art | Picture · `step-concept` |
| 6. TRELLIS.2 → GLB | 3D file · `TRELLIS.2_GLB` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
