# Find a route on a transit map

Upload a map and name two stations. Get the line, direction and every stop for each train you take.

[Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA6VWzY7bNhB-lQFPLaCodnY3aXxLm01gIEmDzaZo0e1hLI0sZimSHVL2uukCOfUBih7b5-i9j5InKYaULTlJf4DebImaGc58P_NGbdRiXijragpq8d0bpWu1UNVcFSruPMlv13VkoyqUxU4evIzIEVpiUoW6UYvTWaF2anEyK9RWLU7unRWq0WTqoBZvVKSbqBbqsbY1ILDrI4GzgBAZbdAROvRX9sq-8sahHOnQA9oaJBnErYMQMWpnQwlPKEJsCYy2VECtmSp5k47ThngHIToPjWMgrFpJoS3sXA8Rr6mUNLn2rY4tXI4FlPKnoulX0YGOAQyGuK9AnlXONpq7VMahgBK-bNGu5WJmBygh-ZrqfMWGOJTwNbFudlD1zGQjBOKNrigXIrGcJ8bouFS3t8UwhA79OIU-9WccwqT6oymczs7yGOZHY9AdruWzSfgVa2rGBGlQk_B6iHs2y4Hn87uzj0UeBvwFGSMNuiBqJkmMc9djDmO6McUFYZ07LvMcLvHgLCW7d_YxLHWuJpNKtRXZ-Fm7Oy3ndxqDoVWFCrsQqdsHlqbuIRaqljqMugJtowOEynUeq3Gw2tZ0IyAgjBlJsdV2DYKDlsDrKvZMgAFqjFjCcm2d_Lc7CdWhrQNoG3RNoOMRmDLgUXrTEmxxB7Fl169bWJF8JdDtbU3sMQQKJXzpejsWFnbdypmQgFWAtpXpaykso32PrxJeBcrMoDXZWubQCOE2aPQRDB-CN4Luil0IEkgA6PoI-F5KsJICKukIhfTaeXA85ryyj_c8y3zcso6USONZ20g1LB9B44xxW6phtTtQNOdJ_NYWHNfE0LDrwFmCofzEidgSFxDII2PMMZDZbUMJL_oIoUWm-qAPEiynYDK0QRtTYSW8YBK-UUoZZIpDgSU81haNtNboEDN9JfN7_B1T7PmqOcWG5aNQgvQBodO5owZXZArobWUIGTzGVvrGFCLrrFehr1opA-XGdwQUgx4UKXMqAZuGKrl0ytPbijiitiU8T4NptDGwRj-UtO4pw-eCYs92vElGtjCQuiQxPQv3ZqpQHd5cumuyQS3U3dlMHnl2nY9TCkn2jNJ86w9bIrrY6pBkVN0WKugfKbF1z8f5vbNRD15PjOW103aUg6djpoP2PLif5SBp0FYt7p4e6UEgrxZKZP2CfugpRMofX9mJAlUtVdfEfyNCLwzaQSv2SecnJ4Oh_S8VEkoexnAkNIArt8l85aO6xUecC3QwyoM9NLSlEKFKNhMKWDHhtaAtagrCi-GAsDTRPJtYZl8Q14p63bs-DBwQqmih1z-YGCZSTGmworglGvq1dRkce0SuWNdryph0DL1cw47AhUBrWSMyXSZG2w_SlfTANRl1U9dNAMNMZsh-zlPzD0lzInEnZIag17YQIbCwbSnb_5oiuKYBQjZa9DKrrOhN0jVPnJUl4U8eH-4sr3Kh2ET5LdPQHGIJT_SG0uFU2XhQD4ygG_GYJLh3xCVlMekKYPIGqzQ88RaDFbXO1KLPV_ZpVhWIbotcw-X5xbPl81cv4Sf44quHF4_g3c-_wPK5PD5_tHx4eZ4enH-zvLyyy-QO9J7MSjGMGzJZaIfOiPxxR7XGSJMFSzD7ug95y9qr-CB0w_2fJkm9IC9WeTDZiSLIQNI85cYrh5wMa3hZwrmtM6yfZ7DCn3_As9Gi4BPBgwhpb5BlguKz3rPzLMV-WsKy2WNXIFNkHuW9ko_3sgDIdFBix3uNLmCdR2d28O7tb69sEHd_9_ZXePf2d_CmT4bXOo5AN96gHWrPQNd2IyscHpa43tcYpRDdpRq8wSij3i8U4v7aenHZcFhvhe9pmygGq8W0QkTuc-n_rtnzB7PZ3wvu94Uy2l5Pdnoj0is-K2dl3z-smN6xiH7eEW8LFd3kyLDBHc6s59P17u6HMY8_SOvh-zGTCwwHcBru5MNw-zX1v8ZbTeOdfhhvevajwUbDGE4Nrph6aiXufeltrRZnhdpo2sq3Hu03aiGbsUf7bf4VKjSkFrPy3ue3t38Bmu0--WkNAAA) · [Graph JSON](../graphs/metro-map-audit.noodle-graph.json) · [Samples and scores](../evidence/metro-map-audit/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Transit map** on the canvas or use the magnifier beside its name in **Outline**. Use a clear map with line names and transfer symbols. In Trip, replace Bell and Reef with the station names on your map. To follow the worked example, download the [sample image](../evidence/metro-map-audit/ternhaven.png) and keep the supplied text.
2. This workflow has 2 model steps. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Trace each train to its last station to confirm the direction. Change only at marked transfers. Verify current service with the operator.

## Check the result

On Ternhaven, the route from Bell to Reef used six stops and two transfers. The planner changed at Market and Cove and ignored the unmarked crossing between Clock and Market. [Run notes](../graphs/metro-map-audit.NOTE.txt#L8)

Follow the arrows from Bell to Market, then to Cove and on to Reef. Count the three red, one blue and two green segments. Which symbol would turn the bare crossing into a transfer?

## Inputs

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Transit map | [ternhaven.png](../evidence/metro-map-audit/ternhaven.png) | `map.image` |
| Trip | Bell to Reef | `brief.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 5 steps. The next table lists the same connections.](maps/metro-map-audit.svg)

</details>

<details>
<summary>How the 5 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source. **Join text** takes the inputs in the order shown. Its separator can include instructions.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Transit map | Supply a picture | — |
| 2. Trip | Supply text | — |
| 3. Read each line | Write a response | Transit map |
| 4. Lines and trip | Join text | Read each line<br>Trip |
| 5. Plan the trip | Write a response | Lines and trip |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 3. Read each line | `tencent/hy4.1-flash` |
| 5. Plan the trip | `tencent/hy4.1-flash` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_metro_map_audit.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_metro_map_audit.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/metro-map-audit.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/metro-map-audit.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves the selected results without repeating the model calls.

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

The commands use the sample from this repository. To try your own file, replace the path after `@`.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named file. Use a clear map with line names and transfer symbols. In Trip, replace Bell and Reef with the station names on your map.

**Trip** → `input.txt`

~~~text
Bell to Reef
~~~

Add this option before `--out` in one command below. Keep the file inputs.

`--input brief.text=@input.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/metro-map-audit.noodle-graph.json \
  --input map.image=@evidence/metro-map-audit/ternhaven.png \
  --save-step look --save-step checker \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/metro-map-audit.noodle-graph.json \
  --input map.image=@evidence/metro-map-audit/ternhaven.png \
  --save-step look --save-step checker \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths and final text. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 3. Read each line | Text · `step-look.txt` |
| 5. Plan the trip | Read in the terminal · `step-checker.txt` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
