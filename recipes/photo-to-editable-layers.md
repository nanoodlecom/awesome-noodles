# Separate a photo into layers

Turn one picture into PNG layers you can move independently.

[Open in Nanoodle](https://nanoodle.com/#library=photo-to-editable-layers) · [Graph JSON](../graphs/photo-to-editable-layers.noodle-graph.json) · [Portable link](https://nanoodle.com/#g=H4sIAAAAAAAAA51W227cNhD9lYFQoA6glXftXOWnAnHsoq4dxBsEQRMUXGkksaY46pDatRIY6Ef0C_slxZDS7tpxW6AvvojkzJkzZy5fk3WSL9LE6DLJF_M0sds_qESX5L98TeRLYsljkiZ-6DDJk4LaFq1P0sSqVj5ce8UeGmS5VGk0pUvyr4nHWy-n2ClWHkFB15An0NYTGDUgu0_2k132bIEsQqcL3zPG87eXZ-MdGKiHQlloaS2HJXZoS7TeDJm8j9432jfwVuxncO1VcQO-wcmCtqAsYKk9cQYXRDdQEUOjDLkUWu2ctjVgWaMDZUuoVedghY22ZTDj-tVvWPgsuUuT2yR_Ok-TIf7aJPnx0fwuHYlyXOx46jtDqtzRFNDdY0i3qpaT-3aPX31ruKHNznAgdmv2QmIEbZ3nvvCa7L8mwTfaQfAbeRZS1MpMVOWwUsVNzdTbMoVWaTsFnwZmlB2AfIMMpXZe28IDGhQ5uBRQFQ1oR0Z5LIEseFbWdYrRFsMD8l5M7D3dY6_nNQ67ONfaxXAmnYVz-OuPP2HTKMm5MeDGyO5F3VKJJsmTmqg2eFhjq62eHWeLWWWUa2ZGhwe_C33a-ZDkbUBr7XpltnGJevZY8-K5oN6UsMKt93Jf1Xmwt0-k_P84ma7vOmIf9Dc5POiYOpdC1bPVUhIpSBqfZPCGOLCchoJxDbGHrmHlMINlg7GOjLaYw6bRRTPZBO2gJefB6Bs0A3gCRieRFwaVncLQZCOyTTNk8HwOG-LSQatuddu32wy-jClcLL5NYSRgl0KR114CdyqcBPdo2laDx1LZAg8dYsmo2sP1s8OQusPwTH-R9Dn5lSeq9_Tr4qcH6J49gq7udbnXyIxpd9jO5Cxoa6CeIzpw0kkehfhlpvRhbdrZ0-y5QBmcxzbJk4_Uw4b1GGNwGHqNEi5vKkObqKBJOC62vl1jfFCQsbFdjzTAs2wOb4QHuBh5gIPv5tn86AVURolEBIBiBE-mjGWiIBYSBOzg1CZKenSbwYeAd3E0ny1eTjkPNxgRGlQlluAw9BaXwYfzH5bw8eo9nF0tc1D7TAX61KiplXIInfSCGAOukYetII2uQpPofRCcoGnIoDjulLYex6rZryK5GHpMRYzx49aecqC9A9rsdx0vYyQFyXCZRhQKVvJO6m1Ftycjbt9gCyr0Ac1QEHGpbcjOBI5Y19oqA4yrXpvSAd6qQmZQJGR5Ba-v4MOPy3NYnp_-nEPXGxNyOyEkya4Ci5sQVMnUpSA_90dM1ICCEp2ubQqMM6_bMDuZyr7wUvRx2gl1jK4hku5xEqIMDguyBaPHODCD2irhZnn-43VM-fdu22wygQvnV5en10s4fX12ep2Do3bUhgPGqncoeWJdNx4OBCz3FpCZOPIzjJK7vFpC0SiusQxK8DxMakBOwTWKOxlV0kefnISwlekaNU1eRnBU-ei6ZtU1uoCi99TLdLHkYY2FJ54VrF13EppiAFBpi9AozduyEhU7fzJKaCvEcabLMrBrjIw1Wpy6eFBfCo5Ah9POqN7plcGI4J4WOn2LxkUvsbgYZw7r2Ma3FSajMKqfextMx5qRjEUGgyYVa3TgGl15WKHfIFp5EG-oSXhglC0dFIacFPk9QBFiQDXrkCss_Anoag-JYtZrceqCxZY8wvt3FzBlVfasMeVShNxq78OqBQdWQpjy-ySWugVtZdyU43CM2CrNMlN5yOAdVsiwnYywGka1yyTfyXCkQmxGN9qu5XOlDcazdOSsoF64Jb5Xx-gyuCRohi6kCfC2MKoNAw1axTduml2vjsbZ9WKcDs_nd59lA7Y3e_uuWUjPZ2ql48suvF3tZFYn-bi43aWJp_0r0_5y_9ZuOB79L7PbQflPZo-_NRv3xfFB2AH_y2rH1HZ-3-zTR9A-iPBRy9OUfWj4893flTB2snEMAAA) · [Saved result](https://nanoodle.com/guide/examples/photo-to-editable-layers) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Photo** on the canvas or use the magnifier beside its name in **Outline**. Choose a photo with separated objects. In Layer instruction, name the object you want to move.
2. This workflow has 3 model steps. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Stack the layers in an editor. Look for halos, missing edges and gaps behind the subject.

## Check the result

The saved edit put the bust on the third of four layers. In an earlier attempt it was on the fourth. Stacking them left small differences from the photo. [Run notes](../graphs/photo-to-editable-layers.NOTE.txt#L39)

Hide each layer in turn to find the object you want. Move it a few pixels to check what was drawn underneath, then put it back and compare the edges.

## Inputs

An ellipsis marks a shortened sample. In **Outline**, expand the input and choose **Read text** for the full prompt.

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Photo | Your image, e.g. `photo.jpg` | `src.image` |
| Layer instruction | Separate this image into editable layers: background, main subject, and any other distinct elements, each… | `how.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 5 steps. The next table lists the same connections.](maps/photo-to-editable-layers.svg)

</details>

<details>
<summary>How the 5 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Photo | Supply a picture | — |
| 2. Layer instruction | Supply text | — |
| 3. Survey — what will separate | Read a picture | Photo |
| 4. Separate the layers | Edit a picture | Photo<br>Layer instruction |
| 5. Guide — your layer stack | Write a response | Survey — what will separate |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 3. Survey — what will separate | `google/gemini-3.1-flash-lite` |
| 4. Separate the layers | `bytedance/seedream/v5/flash/layerize` |
| 5. Guide — your layer stack | `z-ai/glm-4.6` |

</details>

## Use the terminal

[Install one CLI](README.md) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/photo-to-editable-layers.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/photo-to-editable-layers.noodle-graph.json
```

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

Use the paths to your files after `@`.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named file. Choose a photo with separated objects. In Layer instruction, name the object you want to move.

**Layer instruction** → `input.txt`

~~~text
Separate this image into editable layers: background, main subject, and any other distinct elements, each isolated on transparency.
~~~

Add this option before `--out` in one command below. Keep the file inputs.

`--input how.text=@input.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/photo-to-editable-layers.noodle-graph.json --input src.image=@photo.jpg --out ./out
```

**Python**

```sh
nanoodle-py run graphs/photo-to-editable-layers.noodle-graph.json --input src.image=@photo.jpg --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths and final text. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 4. Separate the layers | Picture · `Separate_the_layers` |
| 5. Guide — your layer stack | Read in the terminal |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
