# Make a rigged character

Turn a character brief into a picture and a 3D model with a skeleton.

[Open in Nanoodle](https://nanoodle.com/#library=character-to-rigged) · [Graph JSON](../graphs/character-to-rigged.noodle-graph.json) · [Portable link](https://nanoodle.com/#g=H4sIAAAAAAAAA5VWTY_bNhD9KwNe2gK047Wd3VS3JJscCrQpmi2KolsEI3EkMaY4AkmtVgn83wtSWlteO0V70wf5ZubNm0d-FQ8iu5LCsiIvsr--Cq1EJoorIUUYWorP3DRkg5DiUWTblRSDyF6tpOhFtlmvpLDYxGUfA7oANTkSUpSajPIi-yoKNuxEJgYyhvuISo9BZOJn3BEgOF1VpKCo0WERyN3be3vXOQt4_Aa501SCtoEBodVF6BwBWgUIm1toWJGBXocaEPyODAW2ywg0ppT-vD0FW8LbmoodhJrgM2sbfMLzO22hJ13VwYO2I_6Dpp7cEv7AUNRQc592Gd3kHnKyain2eznxlsCP1KVa57xtb86Je5baCXsTWa-hqIlc2RlwnHOACp0iS-6pbMedVdBjIKdttSjQQk7GDBJyh95DcNyTgRqt8hIQeq0IfGehxpAqz3UFpdNklRmABvLzqgq2BbXhWJcxzVTW9VjX-mpWl9dfKGXvBx-oEdnVerU_lHtLXlc2cXjo8EnNqZ8iE18WqF9Uplm8XG4WpUFfCykcoWerbfWuLNlFbkZVNfh4xzuyXmRiu1oJeQgu_uQOeqcDpZgff3_z07u3d9BGaXAJaEE3WBG0jps2QMlulOXCEaphpkJHJTmyBcVtH355B3XXoGU9Uy-UjpsUpvPkvvNPYrslXzidE7A1w2npGfADOTQG8k4blZrROm7ZBc3WS6gJlYTAzrMEdE38NLbRUDXKtiQKEprUfTReQho6L8E3Edh3rsSCQFFAbfwS7uYJQNP5ADkdy0maCj2naClAfInRJNADuWEkz7PRY74FW0tFIAXfW4bSMAZtK2g1FeQlWIZQx8HSbnyNbxXUZFQcskhHquiHJdxy_A3RbzRbaNmThByLXZUULsHE2dS2klBgQw4lsIM4JbBIQHHHyInDJkZxnSEPGA1DKVLgqUWHgcywhPfYaDMsnnS_hO0KAsPNCnp2kWG2FGvFymFbS2gNaguebIgy8Ev40IW2C8euqtTnNuY-nx8fBkP_4go3F-z0t4MCj7pLtVzyh_edMYucL8tVngoOfECrIjXJ4Hxwughwt0jMpdbnHD0l9t4HR6GoI23BYaQeuAuRowjptYrUBvA1d0aRgzpZ56hhNI0Hxb2dhHpASEab-mgGwCilMcO-ZkOQqig7Y4aYX-zi2M8isu5oUmeDrtIW2EISeExEHiIsOG5kG5J1H9uGjSHvoa-jF8xF5bkMUdkWfOiU5lFlSbhxFCcJ0-P4iUNN7sjniVN-Xow2cmx2PF3GZr96NZ0B27Hb6-2x278-yRbbltChLU5PUU-tyMT9vb2_t7NwLWo7i5WMbAx2tV6P0TbXk7ZWc2eesszmvuyw_w-ubNHyIkeLFk8UjqGbSTyt3qgpl-spl6nw7azwN6PpHc7xizGD0y1v1IuH9fKlkIfkxSwBp6tvRF9fXX8z-mulZneGi7HroSW3US_iRUXbGCT9-dCGtCxnS58CNa3BEBGTiQopKuKGghs-ldrQp5JdgzHjyuRiv9__LYXRdje7cJl44YqnRwSNl7HZZaIdD7o063spAs_WHI_madVEzpEZsz5HPtt1EXsm5mnZvOVmc477ZHT_DzWfo27PUc93XAR-GoZvEvHyHPrZnnGAngMfxH266gh8fYmJ0z2jnJ4jj6o9XRLFYSPuj1EkSmQ3-38AYEoK-qULAAA) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Character brief** on the canvas or use the magnifier beside its name in **Outline**. Describe an original two-legged figure. Keep its arms and legs apart so you can inspect the joints.
2. This workflow has 4 model steps. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Check the joints and skin weights in a 3D viewer. Watch how the limbs bend.

## Check the result

The robot gardener’s first model had no skeleton. The rigged model contained a skin with 52 joints. That count alone says little about how the character moves. [Run notes](../graphs/character-to-rigged.NOTE.txt#L6)

Open the rigged file and bend one elbow. Watch the wrist and sleeve. The forearm should follow the elbow without pulling the torso with it.

## Inputs

An ellipsis marks a shortened sample. In **Outline**, expand the input and choose **Read text** for the full prompt.

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Character brief | A cheerful robot gardener with a round watering-can belly, brass trowel hands, a wide sun hat and big… | `brief.text` |
| Rig-ready reference rules | Full-body character reference, the character standing in a strict T-pose with both arms stretched straight… | `style.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 7 steps. The next table lists the same connections.](maps/character-to-rigged.svg)

</details>

<details>
<summary>How the 7 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source. **Join text** takes the inputs in the order shown. Its separator can include instructions.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Character brief | Supply text | — |
| 2. Rig-ready reference rules | Supply text | — |
| 3. Design the character | Write a response | Character brief |
| 4. Pose and appearance | Join text | Design the character<br>Rig-ready reference rules |
| 5. Draw the character | Make a picture | Pose and appearance |
| 6. Build a 3D model | Build a 3D model | Draw the character |
| 7. Add a skeleton | Rig a character | Build a 3D model |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 3. Design the character | `z-ai/glm-5.3-flash` |
| 5. Draw the character | `nano-banana` |
| 6. Build a 3D model | `tripo3d/v2.5` |
| 7. Add a skeleton | `hyper3d/rigging` |

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/character-to-rigged.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/character-to-rigged.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves earlier results without repeating the model calls.

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named file. Describe an original two-legged figure. Keep its arms and legs apart so you can inspect the joints.

**Character brief** → `input.txt`

~~~text
A cheerful robot gardener with a round watering-can belly, brass trowel hands, a wide sun hat and big friendly eyes.
~~~

Add this option before `--out` in one command below.

`--input brief.text=@input.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/character-to-rigged.noodle-graph.json \
  --save-step paint --save-step statue \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/character-to-rigged.noodle-graph.json \
  --save-step paint --save-step statue \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 5. Draw the character | Picture · `step-paint` |
| 6. Build a 3D model | 3D file · `step-statue` |
| 7. Add a skeleton | 3D file · `Add_a_skeleton` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
