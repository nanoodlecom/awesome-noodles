# Make a sand rosette and album cover

Design a Chladni-inspired sand print and turn it into a square cover with your own title.

[Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA51WTXPbRgz9K5g906rljyTmzXVuTeKZ2plpp8lhtQTJtZcLZhcUrWb03ztYUhJlMZm2J-_YwAPewwPo72qt8mWmPBUYVf7Xd2ULlSuzVJniTYvypqZBzypTLyq_Os_UZvjRq_zy4jxTXjcS9sA6MNQYUGWqtOiKqPLvivGFVa4-6mcEDVH7AgJFZEaQt3arrgFDawxf_Bf_HqOtPGi4q50uvD2zPrY2YDFktsF6TnncBQ-WwXomwf3W6YADDvSWa9hQF4B6D2zZ4ULAhw7TXx8EoyG25QLuqPMMXCO0yNrFBfyOuki_GPASQqrqiJ6hpACm1r7CCEwpLjXHQVsXF2q7zUYVhab11UHKJMaRjpczQu57mxPy1oNeRQ7a8F7IRAlftGG3AbRVzdCS9YwFUMcY9sQ-R4RehwYqckVitAopnLvwrSMbBypHHHjj8CcM3r77AQOJ7ObNcL_GUIvGjTaBoK2JqQq6rYHKw-wHVUtbdQGBPDRauK6cNs8LuPcIBj2jeKN01O_mriFaXzmEYH0leLZAz9ZolwGu0bsNxFYbLEZRwHpoAxrhHog1W_LaQdw0DXLYLOAxaIOA2tRDxlCmFHt5jKKx6cIao9QqrR8VhFvHGLxmTAbhnsCQoxCFSeyMwRjtGsFZjzEDj2K0xr5IdLOAD6jXCKtAukhe8-hSAeNQ-0EDWCH3iD7hu66xnroIwRYVxgU8inuHvmKPzqVhG_JrDJVUfUaIrH0hIvV6LSm3UGIPlbOeUy1HFBEa6zFoB0UXGYxmUw8FxTbC0o2qsG0joC_gSQKtj7YYqI-rWQbd4AI-UTJGBrR6QsMxg2AboAArCgWGqfOezg-2eyLrR9tdD767Xg6-u7g8-O6OmpVMQNa8sAGNDDMeOTBiq3Il12BSqdU23bexmG10hUO15O6Nyn9k8nSQjgo0VKBTuWqQ9S9NF_EswZ1dqExF-7dkLnO5rmsdrB4azNVy0o3TG-p4buX23cyc37t0qva5Jzv3KAeTaxuHtSqGQ3t8PifHeAG_IbZpgBRsZWUn0k0ajSRWXsADDoezJOeoFy-Nt9KRvGuEFTFTI0vmdKgwGx3ctS0GoyOCkwsmWJ8IiGs5t_jCUx8kyJ_JsVze_EiPXe6JHO8_PzzCrx_u7z9OlU-9zLluKLFR-c35qe1ui2LkzTQ3gVnPJZUPpbCwI6vl9XhZL3es3kxKHSb0_1zXBmpaEUBtt18z5ax_nnz2nYSUgRrBlH8Jjj5iLQXeDWCbKaZJVFrWMUBPJb2YQRw_Kf8WbzXFuzzFm8bOgu32e4wZNZiAXp2C7uf4M-C9YeaYX5-C7uz4XzCP2L85xXxFbjher0F3jjkOOuC-nRHgVR-zzb7C3Sv7NVNekOVIO3m8y9TaYi-prfZ_qFxWtdX-z-EVjXao8vPF1c12-w_9hYdRlAoAAA) · [Graph JSON](../graphs/chladni-check.noodle-graph.json) · [Samples and scores](../evidence/chladni-check/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Sand motif** on the canvas or use the magnifier beside its name in **Outline**. Try six rounded petals in coral and ivory sand. Set Cover title to SOFT SIGNAL.
2. This workflow has 2 model steps. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Count the petals. Read the cover title and look for changes to the sand trails.

## Check the result

The DUST BLOOM print had eight pointed petals with alternating gold and turquoise lines. The cover moved the design up for the title and changed some details at the center. [Run notes](../graphs/chladni-check.NOTE.txt#L6)

Follow one tip clockwise to the next. Do the two petals have the same number of separate sand lines? Now compare the center on both pictures.

## Inputs

An ellipsis marks a shortened sample. In **Outline**, expand the input and choose **Read text** for the full prompt.

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Sand motif | An abstract rosette with exactly eight pointed outer petals. Use warm gold and bright turquoise sand. | `setting.text` |
| Cover title | DUST BLOOM | `title.text` |
| Sand texture | Overhead macro photograph of a Chladni sand figure on matte black. One centered flower with a single ring of… | `style.text` |
| Cover layout | Turn this sand design into a square album cover. Keep the original motif and colors. Set the following title… | `layout.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 8 steps. The next table lists the same connections.](maps/chladni-check.svg)

</details>

<details>
<summary>How the 8 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source. **Join text** takes the inputs in the order shown. Its separator can include instructions.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Sand motif | Supply text | — |
| 2. Cover title | Supply text | — |
| 3. Sand texture | Supply text | — |
| 4. Cover layout | Supply text | — |
| 5. Combine art directions | Join text | Sand motif<br>Sand texture |
| 6. Add title to layout | Join text | Cover layout<br>Cover title |
| 7. Sand print | Make a picture | Combine art directions |
| 8. Album cover | Edit a picture | Sand print<br>Add title to layout |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 7. Sand print | `meta/muse-image-2` |
| 8. Album cover | `meta/muse-image-2` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_chladni.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_chladni.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/chladni-check.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/chladni-check.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves the selected results without repeating the model calls.

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named files. Try six rounded petals in coral and ivory sand. Set Cover title to SOFT SIGNAL.

**Sand motif** → `input.txt`

~~~text
An abstract rosette with exactly eight pointed outer petals. Use warm gold and bright turquoise sand.
~~~

**Cover title** → `input2.txt`

~~~text
DUST BLOOM
~~~

Add these options together before `--out` in one command below.

`--input setting.text=@input.txt --input title.text=@input2.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/chladni-check.noodle-graph.json \
  --save-step paint \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/chladni-check.noodle-graph.json \
  --save-step paint \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 7. Sand print | Picture · `step-paint` |
| 8. Album cover | Picture · `Album_cover` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
