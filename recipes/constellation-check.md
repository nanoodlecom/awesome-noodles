# Hide an initial in the stars

Make a night postcard that hides a secret letter above a place you remember.

[Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA5VWwY4bNwz9FULnWXfXm2yTuQUpigJtiqIJkBZND_SInmGskRSRY8cJ_O8BNfba6W6D9iZI1Bvy8fFpPruta28aF5Mnce1fnx1717ruxjVO95lsncaRorrGfXTt7XXj9q5dPm1cxNGOXysWhYEKucbtXHt7e9e4NVPw4trPTumjutb9xJ4AI3BkZQzAEXQgEMUi7-K7-Ao3BAiR-0EhJ9EOiwcdUGFgTwIIQl0hhUCqVABXaWs3csCOYJ8mKDTSuKKyMLw5qx3rAL_VCE3nAHhT6tZAELD0JApoB3M6sC5phEBrrZcsowW8rWcqMHA_AEYPnrOA7rijBbw6nYa0q4eFhU6n7nBojrQKqXLsz9xWdi6JvV0u75l9kPi3CH4RIRWMPYFSVAiscx1GAUdIEdA2NRBkjgQsAaNvjNcOSyCFDmMiyFMI5AFlSIWaWozx5LFs6kWBkUtJhbz1EEGUQ4CAGyu0ccKf6CKtm9sn5-qPvf9G9XdPrs-6mtt9vvSvpb-9YPj99Rn-feI4wz-5fjrL9vkZ_2Uac5JZBSfBPfoVoexaZ6J6ARuiLCbVe4nm6dOnQA2spxBgFYg8yIcJCwEWXcDv3A3Qpwm7gawJI_tZ46swEWTMVBqgQD1Ghb4gxz1IV4hiLhwVrMSpkDQgaa2AOibJAxXuwFPWoYE-pB3HHjAX7pLOHZvKhymxEGDXUVRZwJsq9uilw1znbi-nIVwl1TSCDlx8U3emnKmA7tK8KWD1eKIMHD33CWSzX0Cd6RTpNJn1VodCD6Z8sweUefy3FJU8dCmKUgionOICfii4q1B1HkEGjrWmOpXrNJWrnIwOGzNABcJugC6VWOmLfj610lcUPaQ1sAoIxz5YsSVtaAEv0xQVaEtlD_OFFa1TsTZwtLlsgGMXJm-ftrw5RioVURbwOhdCf5QLRxVDimH_qF38mAq8gkkI6CN2alG8JVhxf_SYygwLpOKthJB2TbWWfy5nqLf_A-oxlHk5YyF4Xq-pVJeYvdTA30-ilbS0i_eMyj2lsoCfrf9WvumipJ3AjkIAzFXopi8s1YHstbAW6EBytHjAYN1V812Zjbd-er63ZdqZ-w5pCh4G3FbXs_GdvSfpSatcgEfsOR518wvV4NNLAkIZCyot4EUIkHS4N3VTsNp0ra3ZZmU2LxtZwK8Jtiy8CgTBDK4B3efUF8zDvjnmafPHfZQGOsz26QZWlW9IBXaoVEYsm7ka-cq4gAW-MsZqJzfPn549q8rvbFtWIM2-9f2zZw98y162bxvWmDwF17qRFL8bJ6GrCnm1dHMarnU3rT3wWyxciRTbcofD340LHDcXPwLB4kzhBmw_CV-9YjkVPfn4oXGaLqKqEx8D8MKhw_Ih4tnk_yvi6hLx9iHiZeyjYCfSjzG5pDHrTEE0VHuRQl0sG2cCtbsZ4x-uXT5rbPWna2_uGicdBnLt9eJueTh8AdiTBbRPCQAA) · [Graph JSON](../graphs/constellation-check.noodle-graph.json) · [Samples and scores](../evidence/constellation-check/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Place to remember** on the canvas or use the magnifier beside its name in **Outline**. Describe a favorite spot with two or three landmarks. In Secret initial, try M in place of W. Give a friend just the picture.
2. This workflow has 1 model step. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Trace the largest amber stars from left to right. W starts high and dips twice. M starts low and rises twice.

## Check the result

The first M above the canoe was missing its middle star. Specifying a low, high, low, high, low sequence restored all five points and left the path for the reader to find. [Run notes](../graphs/constellation-check.NOTE.txt#L10)

Sketch five dots from left to right, high, low, high, low, high. Trace the shape, then turn the paper upside down. Can you give two people different initials with one postcard?

## Inputs

An ellipsis marks a shortened sample. In **Outline**, expand the input and choose **Read text** for the full prompt.

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Place to remember | An orange tent lit from within on a little pine island, a scarlet canoe pulled ashore, and the dark pines… | `setting.text` |
| Secret initial | W | `initial.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 4 steps. The next table lists the same connections.](maps/constellation-check.svg)

</details>

<details>
<summary>How the 4 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source. **Join text** takes the inputs in the order shown. Its separator can include instructions.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Place to remember | Supply text | — |
| 2. Secret initial | Supply text | — |
| 3. Compose the postcard | Join text | Place to remember<br>Secret initial |
| 4. Star postcard | Make a picture | Compose the postcard |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 4. Star postcard | `meta/muse-image-2` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_constellation.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_constellation.py
```

</details>

## Use the terminal

[Install one CLI](README.md) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/constellation-check.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/constellation-check.noodle-graph.json
```

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named files. Describe a favorite spot with two or three landmarks. In Secret initial, try M in place of W. Give a friend just the picture.

**Place to remember** → `input.txt`

~~~text
An orange tent lit from within on a little pine island, a scarlet canoe pulled ashore, and the dark pines mirrored in a still lake.
~~~

**Secret initial** → `input2.txt`

~~~text
W
~~~

Add these options together before `--out` in one command below.

`--input setting.text=@input.txt --input initial.text=@input2.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/constellation-check.noodle-graph.json --out ./out
```

**Python**

```sh
nanoodle-py run graphs/constellation-check.noodle-graph.json --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 4. Star postcard | Picture · `Star_postcard` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
