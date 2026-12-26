# Race a knight through the night

Pick the first jump for a knight delivering the mail. Reach the postbox in as few jumps as possible on a 6×6 board.

[Try without a key](https://nanoodle.com/examples/library/play/knight-check/) · [Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA6VW227cRgz9FWJe2qKKure4rt6cdFOkCNaB4wAJ6j7MStRq4hGpzIx2vQn2O_pB_bGCM1qvHKdBgb5JoyEPechD6rPaqmKaKeIKvSr--KxMpQpVTlWmwr5Deea2RQoqU6RbOXgTtAvQoEOVqTtVLGY_Z2qvivk8UztVzBeTTNUGbeVV8VkFvAuqUFe6RNBwS2bTBAiN437TQGgQ4skN3dBrU97Gk9o4H-BD33ZQsztZVWjNFp2hTbzWamNzuEJdJkcd-7DmOzAE2kONu-jCy0vH3pu1RWACDWd__3UGa9auygU35bMzoYH33LsRfA7PuacQvSdfhuD95VvQVMGz5ZvrHK4bNA4qU9fokEoE33BvK8CPvbawfHd9dZHDUkKM-WwYPYQdg__Ya4cemBB2eh89yrMuHXufgdVUSaKlRe2A6xjD2nJ563N1OGRDoTyGYGhzqlak-75UvybG9uC4D0O55rNYreli8Y1yJU4uZjf0wpDxDbw4u6FnAo8VPFvAcqEOmfLmE46sppPJKTLtb_8tqi9YfhDW4pthPZ9-BfZshPphcgL9wIZOoFfCQKT5S-TFYujf8_MIPftlMYb22KlCCRFiNuK-Mg7LwO6EaG17AnzObacdwppDk_j3Ce98Pnmgl6cPMm25QqsK1RofnLba_DQ8PXn6pLbaNypTfu8DtolJEAxpjggBtaEK3aCbJBvRCXT9p08WY7-Coa4PsDFb9KDBS6kz0GJqfJOlLsPqvkW_Zwery9XyhyzSF6Vm9R7ddx7Khj3SQOnQszm89aI0u08ig0oHDbXjNtpG9BxeW70f5AjrPQyCTDIs2fYtebiAwPAimVqsg7y6mJME4njnYQo66XPNIQgCw9nxKHCXwyXhcX5EBZaNpo2IsMEBR-BnR4_yMgV2sDUlwhad1xmgCQ068GZDOfzet50ok7foBkWC8cIe5rBCObVJzaDTd3FnUW9xCFQGD1yAw9A7kojlOJZBHGlreYdpNF32QUqFd7oMdg-1CMcakrlRSxEMgWggseYNbSyC73SJPocVQ9dTGXodDFMGeNdZTcMLO6hlXPn8hi5fL1dQc4KV_DGODIsbbR9WdmiJOGFpD-wqdNGXtAeYGrDtwj6_IZmRY49xXBsybd8OVYhz9Tj0fMMuoA9DD0cqBC6m9bV-a3mLObyk0vbVkbok7TishJYGwRofhKihkXN4WY_2yzEn48HYlOzOmYBxwL989Wr528WraJK-rfsAPTnZNlo2yemuJJ_fkOyD_5F0zJVYlFvicUh9O88Y3eOYYiBDUHEBPYpKok7BtIb6pIVoFQ9jRfWxnZp91yDF4iYVJEPjoSe91cYKcmxWUX3fdehK7UVb7CpDOsiQoQoqLE2rLRgKuEHnowJi5lzDalivUjEPqx-n9zWT4Ypth06H3qEqJvk0Uw61ZzK0WdY1O1kMlncqU62-u-ZbJK-K-dlkMl4Vx5E5XUwOhz8zZQ3djn54rPzwyJyRu_Iz9GC3dgkkrptDpgKPbsWNM1zQo-1gZ489pp34X72tx97mj72N737V2WhBDdc6x20XVGSAxPF8KlRUqpB1uzW4E_NO0ztVzM4zeXqvitkkU77UNtJ_Pjsc_gGMeMr7NgoAAA) · [Graph JSON](../graphs/knight-check.noodle-graph.json) · [Samples and scores](../evidence/knight-check/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Your first jump** on the canvas or use the magnifier beside its name in **Outline**. Set Your first jump to C3. In Delivery route, change Blocked B4 E4 to Blocked B4 D5. Can you tie the fastest route?
2. This workflow has 1 model step. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Count the jumps in YOU and BEST. Their difference should equal EXTRA. Each jump goes two squares one way and one across, landing clear of the blocks.

An answer can contain illegal jumps or miss a shorter route. Check it by hand or with the saved offline board.

## Check the result

Choosing C1 added two jumps on Pine Pass. On Island Post, Mistral 5 Nano counted five squares as three jumps and reported a negative penalty. [Run notes](../graphs/knight-check.NOTE.txt#L6)

In the saved board, open “Check a Nanoodle reply or set a route” and choose “Find a mistake”. Count the spaces between the five squares on the YOU line. Fix its jump count and EXTRA, then check your answer.

## Inputs

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Your first jump | C1 | `ask.text` |
| Delivery route | Start A2 Finish F6 Blocked B4 E4 | `setting.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 4 steps. The next table lists the same connections.](maps/knight-check.svg)

</details>

<details>
<summary>How the 4 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source. **Join text** takes the inputs in the order shown. Its separator can include instructions.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Your first jump | Supply text | — |
| 2. Delivery route | Supply text | — |
| 3. Route and first jump | Join text | Delivery route<br>Your first jump |
| 4. Compare both routes | Write a response | Route and first jump |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 4. Compare both routes | `mistralai/mistral-5-flash` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_knight.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_knight.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/knight-check.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/knight-check.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves the selected results without repeating the model calls.

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named files. Set Your first jump to C3. In Delivery route, change Blocked B4 E4 to Blocked B4 D5. Can you tie the fastest route?

**Your first jump** → `input.txt`

~~~text
C1
~~~

**Delivery route** → `input2.txt`

~~~text
Start A2
Finish F6
Blocked B4 E4
~~~

Add these options together before `--out` in one command below.

`--input ask.text=@input.txt --input setting.text=@input2.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/knight-check.noodle-graph.json \
  --save-step director \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/knight-check.noodle-graph.json \
  --save-step director \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths and final text. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 4. Compare both routes | Read in the terminal · `step-director.txt` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
