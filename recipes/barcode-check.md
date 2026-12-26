# Catch a shelf label mix-up

Check the digits printed under each barcode against your stock list. Add scanner readings to catch a code that belongs to another product.

[Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA4VVXU_jOBT9K1d-2pVCJkkDlEhoVQqzVEBBUDQzWvbBTW4bq44d2Q4lA_3vKzsJCWU0--bE9_Pcc49fyTNJQo8ImaEmyT-vhGUkIWlIPGLqEu1ZFgUKQzwiaGF_PBiqDOSokHjkhSTRoUdqksSBR7YkGUVHHlkx5JkmySsx-GJIQqbUpDlQ0DnyFXC6RA4FezmoyifxJKY5phswOULG1sxoKBUTBjOoRIYKkKY5LKlKZYZA15QJbaCWlQJtZLoBzrTxYZJloFMqBCpQSDMm1hqMhLRN7bxNTg0skcv2kgppclRQKplVqfFtNU1_W2ZyuHaFlrk00od7pFlTS1eeqIolKg-YSHllEwJvEsNPVFL7MJVixVQBVNSQMZ0qLKlI6yY4fe_JlovKJ7ud1w0g-u0Auq7BsFLvTSH6zRhuBXatQmlxklsfbhxAFn0bH6Rw52ZGVGSwQSzdL9cUUOM-tEXJ4fWoEShkVOewksr1WjCtLQx78_BhkSMUMkMO9kYaZ-HiLanSLtyt4DVoFBlk1FA7Z2sLOqcKhxC5qfQoVSWXNOtBGoyuASgexR94GgRDgFhB19ZtkECjMUys-xQOxF9MoY0fhC7-4cmhSxCP419M4K5F_w0a_zd4SKldAU5reJC0hDcIgvgkOg5HJ0F0PPgcHwXBk7hhwuwb2ptPhndM4KeIx-FoaDiOj57ELf0ccBwf7X2SnUc0-4mDZqJwPGCs3WFUPVqcFz1Y_YY7XrWcPRmdOMjCsJlJHH6AzBHF4S5SFOZLXsd-eLDiVOc2DRYlKmoqZRMExCMFfVnIDQpNEhKNgph4RNfaYNHgLleWhu_8t5VpR3BHfbfK-8rTLqj2YbYWUiFY6VFVapgUGljDXEtTH-b43BL9nc5WGFaorOxZBksFKSrDVnW_-t32LWtXjwfChZHK6gFc2c37ICkeKCzkcyuUoEuaotOZsm4JZRuylAJ8oanhtdUtUykB0u6VyZmG3MmNs5QCrQg4Meg1sCfpXQvHR7rCG0wcBk9iKouSKmx0sQGxUTdn78OZNDkUrsdTuJksppc-zGUDyB8Hf7oiHOaNEWo4hbv72XwBt1c-fFNSrNt7V_8pfJ19bwy62wbb5vL-4mE6mbdZt-76FKaXF9MrOLtdXPpw0wqTVFCJlCNV3ZNz-t7rX66o-4vJOUz-nszm3VDWFWrdh-h41DseOMevs_k5XE_OLq59eBQbIbdiYLs3pMblcX49e1hcnPsflqzjbhRGu92_HuFMbAZvNLdv9ErJwtra93ugiaVUVmwaUdt5xMiBUb-p72brcKB7PPocuNfC1scpwP9GLpUsSkNc-cIGt4vOu8Mzw631Lqn4TpLwyLOnHyQJDz2iU8qRJIE_3u3-A5dwalSlCAAA) · [Graph JSON](../graphs/barcode-check.noodle-graph.json) · [Samples and scores](../evidence/barcode-check/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Label photo** on the canvas or use the magnifier beside its name in **Outline**. Upload one clear photo of up to four labels with distinct product names. In Stock list, replace the rows with each name, expected code and scanner reading. Put a dash in the last column if you have no scan. To follow the worked example, download the [sample image](../evidence/barcode-check/soap.png) and keep the supplied text.
2. This workflow has 1 model step. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Read each printed number, including leading zeros. Confirm any discrepancy with a barcode reader.

The model reads printed text. It only uses scanner readings you supply. A match cannot establish whether a barcode will scan.

## Check the result

Clay Soap had the right printed digits. Its scanner reading belonged to Mint Soap. The report asked for a rescan. Oat Soap had the opposite problem, a typo under bars that decoded to the expected number. [Run notes](../graphs/barcode-check.NOTE.txt#L6)

Compare the last six digits of Oat Soap with its stock row. Next, cover the Scan column. Can you still tell that Clay Soap needs a rescan?

## Inputs

An ellipsis marks a shortened sample. In **Outline**, expand the input and choose **Read text** for the full prompt.

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Label photo | [soap.png](../evidence/barcode-check/soap.png) | `photo.image` |
| Stock list | Product \| Stock \| Scan Clay Soap \| 004927139027 \| 004927138600 Mint Soap \| 004927138600 \| 004927138600 Pine… | `setting.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 3 steps. The next table lists the same connections.](maps/barcode-check.svg)

</details>

<details>
<summary>How the 3 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Label photo | Supply a picture | — |
| 2. Stock list | Supply text | — |
| 3. Check the labels | Write a response | Label photo<br>Stock list |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 3. Check the labels | `tencent/hy4.1-flash` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_barcode.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_barcode.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/barcode-check.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/barcode-check.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves the selected results without repeating the model calls.

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

The commands use the sample from this repository. To try your own file, replace the path after `@`.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named file. Upload one clear photo of up to four labels with distinct product names. In Stock list, replace the rows with each name, expected code and scanner reading. Put a dash in the last column if you have no scan.

**Stock list** → `input.txt`

~~~text
Product | Stock | Scan
Clay Soap | 004927139027 | 004927138600
Mint Soap | 004927138600 | 004927138600
Pine Soap | 004927139713 | 004927138846
Oat Soap | 004927138846 | 004927138846
~~~

Add this option before `--out` in one command below. Keep the file inputs.

`--input setting.text=@input.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/barcode-check.noodle-graph.json \
  --input photo.image=@evidence/barcode-check/soap.png \
  --save-step checker \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/barcode-check.noodle-graph.json \
  --input photo.image=@evidence/barcode-check/soap.png \
  --save-step checker \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths and final text. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 3. Check the labels | Read in the terminal · `step-checker.txt` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
