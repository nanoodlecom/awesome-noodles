# Play a silent password duel

Watch a four-second clip, guess the four mouth shapes and see if you can beat a vision model. Each player gets one point per match.

[Try without a key](https://nanoodle.com/examples/library/play/read-my-lips/) · [Open this version in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA41V247kNBD9lVK98JIJfV0tkUZotQzwwLKIGYQQzYM7riRW2y5jO9PTjFriN_g9vgTZSXdnZxfop-4kleNzqk6dPOMjVvMCLUsKWP36jEpihfUcC4wHR-k_G0M2YoFWmHTjPgofoSNPWOATVqtZgQes1rMC91gtl7MCG0VaBqyeMdJTxAp_0OIAAoLSZCM4EcKevQTZk97Yjf1ZxLoDAQ33_iZQzVZCrZUroO0pBIgd5WdguI8dhE44CiCshEAEqoED91ALC1sSEQQ8qqDYgmFJuoQ7UXfgtDiQh5ZiALYEjlViQh5MOrxMNAZlexU7uB-YJhIlfJNJbKlhT-B7a5VtS3jbUb3L1PI5f__5VxhIZs6JXyuUDTGXOPINe0M-l-3oULxgUbP3VMesoIQ38HtPIWYRwu_AkLABRO5ciQXWrNljhQfSmvd4PBanyWnlLrN77J1mISezu8gah7ccprf8YhzfbDq-C27jhaEwQT7fGJHf5hFSanWSMKC_Xv0X-gm0whUW2AqHFSbjSZWkhTQMLIbfe6qxwlm5nkgVYXfhk312IcOSIDksfMhj_Ukao0ffwS1o5QJEbil25Df2zbfpnvAtATuyo_2yQSLbticIHe-VbTf27g5uYa8kQWSO3QFar-zGvn8PtxCM0Bo891aC6-sdeTwWGNQfNDl_vlxctHkSkvxFntbmou6XZDJ2ju2wl09YzRevB4WLxShxtZ5KzA7FCo0K0Qst1Ofjv5v1TaNF6FKjDyGS-fdlbYWhEh5Oq6iMaJPJPYGywF6SHzydH2RPD15-l50x7Ml5e9M72SxDdeT8Kje5Tost6ZBK0lUfyH8WQFNLVpbw3fAwbbsnl0_4KRB8CQ17EGBUCMq2BXRKSkrEQJitanvuw0CghAefYiKflEFzkgh7gDSJ07FO1bH3lNJCH0AEkCKKEr5isBzHXMoWgy0p20JwvCNbgLINeVCSbFQxrbmHhtOWQgoD39dpq0_iTLmxP1LsvYW4Z9DKUijha-VDzBegxvPPCXjpzdjyQE54EUnC9gBJuiYITtQJ6H6I0ozUqkcaAyp07GMKyV5oqHVP514HYejTwMkkCfJ7BudJmK1OhRBq9pQjKZJx5EXqGVazAo14ekgdCVjN12nhPInAKTrvmoZ92rgcXZNFODlw_mp1PP5WoFZ2N_kq6RQOjWeTatMX65J3bgB8VJI4QUae1Jyj6sOq87Lpxce4Q7iML-QFfYl6XtGxyHk2Lk5hlx_DvqSSr-f_i61MO58ir65EXlyDvJgir69EXl6DvJwiv7oSeXUN8gqzQWyCXiejSKxeHf8BdqlC_s4IAAA) · [Graph JSON](../graphs/read-my-lips.noodle-graph.json) · [Samples and scores](../evidence/read-my-lips/README.md) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Silent clip** on the canvas or use the magnifier beside its name in **Outline**. Upload a sample round or record a four-second H.264 MP4. Hold one mouth shape per second. In Code words, give each shape a short name. Keep the winning order off the canvas. To follow the worked example, download the [sample video](../evidence/read-my-lips/orbit.mp4) and keep the supplied text.
2. This workflow has 1 model step. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Guess before running. Check the model’s four guesses against the performer’s key, one point per correct beat. A question mark means a pass.

Use only clips you have permission to share. Four stills and the code words go to the provider. This game does not transcribe conversations.

## Check the result

Reef repeated a shape and changed the code words. Mistral 5 Flash got both uses of the repeated shape right. Covering the mouth in the control drew four question marks. [Run notes](../graphs/read-my-lips.NOTE.txt#L12)

Try the two rounds in the offline game. Enter your four guesses before revealing the saved answer. A replay is free. Can you match the model on both rounds?

## Inputs

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Silent clip | [orbit.mp4](../evidence/read-my-lips/orbit.mp4) | `clip.video` |
| Code words | M = lips together AH = large open mouth with tongue showing EE = wide toothy grin OO = small round pucker | `ask.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output. Stills from one step to another share a wire.

![Diagram of 4 steps. The next table lists the same connections.](maps/read-my-lips.svg)

</details>

<details>
<summary>How the 4 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Silent clip | Supply a video | — |
| 2. Code words | Supply text | — |
| 3. Catch each beat | Take stills | Silent clip |
| 4. Your opponent | Write a response | Code words<br>Catch each beat |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 4. Your opponent | `mistralai/mistral-5-flash` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_read_my_lips.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_read_my_lips.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/read-my-lips.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/read-my-lips.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves the selected results without repeating the model calls.

Install FFmpeg with ffprobe for the local media steps. Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

The commands use the sample from this repository. To try your own file, replace the path after `@`.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named file. Upload a sample round or record a four-second H.264 MP4. Hold one mouth shape per second. In Code words, give each shape a short name. Keep the winning order off the canvas.

**Code words** → `input.txt`

~~~text
M = lips together
AH = large open mouth with tongue showing
EE = wide toothy grin
OO = small round pucker
~~~

Add this option before `--out` in one command below. Keep the file inputs.

`--input ask.text=@input.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/read-my-lips.noodle-graph.json \
  --input clip.video=@evidence/read-my-lips/orbit.mp4 \
  --save-step frames --save-step reader \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/read-my-lips.noodle-graph.json \
  --input clip.video=@evidence/read-my-lips/orbit.mp4 \
  --save-step frames --save-step reader \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths and final text. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 3. Catch each beat | Stills · `step-frames` |
| 4. Your opponent | Read in the terminal · `step-reader.txt` |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
