# Twelve workflows you can test yourself

Flip one cell, catch five mistakes or read a postcard from the side. Each example below has saved results you can try without a key. **Recipe** opens the instructions and an editor link for the tested graph. A fresh model run can spend credit.

| [Change a collision](../life-check/README.md) | [Find the rule](../rewrite-check/README.md) | [Break the illusion](../kanizsa-check/README.md) |
| --- | --- | --- |
| [![Four gliders meet a growing ring](../life-check/pinwheel.gif)](../life-check/README.md) | [![Four rows of sleeping foxes and moths](../rewrite-check/woodland.webp)](../rewrite-check/README.md) | [![Four blue moons frame a square with no outline](../kanizsa-check/night.webp)](../kanizsa-check/README.md) |

## Where to start

I ranked these by how much you can discover or get done on the first try. The measurements answer a different question for each workflow. A good score on two examples says little about a new input.

| Rank | Try the saved example | What changed in the comparison | What happened next |
| ---: | --- | --- | --- |
| 1 | [Flip one cell in Life](../life-check/README.md) · [Recipe](../../recipes/life-check.md) | Flash and Nano both placed the starting cells correctly. Nano cost 44% less on Pinwheel after the reader learned to ignore padding. | Both scenes matched the reference through 64 turns. One flip took turn 62 from **152 to 11** live cells. The offline player computes the turns. |
| 2 | [Proofread a chart](../bar-chart-audit/README.md) · [Recipe](../../recipes/bar-chart-audit.md) | A two-step reader stopped at 5/9 correct rows. A short, single-call prompt matched the direct baseline at 9/9 for 10% less. | **22/22 rows**, seven real issues and no false alerts over three charts. It checks printed labels. Check bar lengths by eye. |
| 3 | [Play a silent password duel](../read-my-lips/README.md) · [Recipe](../../recipes/read-my-lips.md) | Kimi and Mistral tied at 4/4. Mistral cost 40% less on the same clip. | **4/4** with new code words and a repeated pose. It passed on all four covered cues. This game uses deliberate cartoon poses. |
| 4 | [Read a sideways postcard](../anamorphosis-check/README.md) · [Recipe](../../recipes/anamorphosis-check.md) | Starting square and stretching locally raised the revealed sun’s roundness from 0.330 to 0.995. Wider margins restored whole-word recognition at 0.994. | The whale card reached **1.000**. OCR read both words only after the squeeze. A person can still guess the strips. |
| 5 | [Grow a ceramic mural](../rewrite-check/README.md) · [Recipe](../../recipes/rewrite-check.md) | The simple rule placed **48/48** tiles. Three more elaborate versions got 46, 45 and 46. We kept the original rule. | A new seed placed **16/16** lemons and stars. The scorer reads backgrounds. We checked the motifs by eye. |
| 6 | [Find a transfer](../metro-map-audit/README.md) · [Recipe](../../recipes/metro-map-audit.md) | Direct and two-step versions tied. We kept the extra step to show the line index, with 31/31 station entries correct across the maps. | **5/5 train legs** on two fictional networks. It found the route with fewer transfers and withheld directions to a missing station. Direct Tencent cost less. |
| 7 | [Read a treble staff](../sheet-music-check/README.md) · [Recipe](../../recipes/sheet-music-check.md) | Kimi matched 1/6 notes and durations. With guidance it added an extra bar. Guided Gemini matched **6/6**. | 5/5 on a new three-beat exercise, **14/14 beats** across the two. Only clear, simple printed exercises were tested. |
| 8 | [Play a guitar chord](../fret-check/README.md) · [Recipe](../../recipes/fret-check.md) | Flash and Tencent got 12/12 string actions, Nano 10/12. A correct fingering still came with confusing strum advice. Naming the downstroke direction fixed that example. | **30/30 actions**, 5/5 starts and 10/10 finger labels on five diagrams. Only Fern was fresh after that last change. |
| 9 | [Make an album cover](../chladni-check/README.md) · [Recipe](../../recipes/chladni-check.md) | Thickening the ridges took the median from two to five but nearly lost the turquoise. Separating the colors kept **four** ridges and restored the palette. | Five ridges on repeat, four on a new six-petal cover. All three selected covers had the requested titles and petal counts. The cover step can redraw details. |
| 10 | [Turn the moon stickers](../kanizsa-check/README.md) · [Recipe](../../recipes/kanizsa-check.md) | Moving each moon outward saved **4/4** motifs, up from three. The first orange design missed the centers. Smaller slices restored the cutouts. | Ferns kept all four gaps, with a faint shadow. Rotating the stickers dropped aligned edges from **4/4 to 0/4**. Perception varies. |
| 11 | [Make a game countdown](../echo-check/README.md) · [Recipe](../../recipes/echo-check.md) | Plain echoes scored 1/4, Sonilo 2/4 and a 120 BPM countdown **3/4**. The generated repeats did not fade reliably. | The laser also scored 3/4. The separate free mixer got **4/4** on both sounds, with 500 ms gaps and a 13.2 dB drop by hit four. |
| 12 | [Clean a voice note](../clean-voice-rescue/README.md) · [Recipe](../../recipes/clean-voice-rescue.md) | On the ferry, waveform improvement rose from +0.76 to **+9.17 dB**. Scribe reduced three errors to one, still changing “blue ticket” to “boat ticket.” | The kitchen clip gained **16.16 dB** and kept all 16 words. Neither transcript improved on the original with Scribe. Both clips use synthetic speech. |

## Models and cost

The [trial log](trials.tsv) covers 87 attempts, including sample preparation, unsuccessful settings and follow-up transcriptions. There were 80 complete responses, one empty reply, two partial audio runs and four rejected settings. The runners marked **106 model steps complete**. A completed request can still give a wrong answer.

| Selected model | Example | Reported USD for one example |
| --- | --- | ---: |
| Mistral 5 Nano | Pinwheel | 0.000289 |
| Mistral 5 Flash | Orbit game / Amber guitar diagram | 0.000185 / 0.000282 |
| Tencent HY 4.1 Flash | Coffee chart / Ternhaven map with index | 0.000214 / 0.000423 |
| Gemini 4 Helium | Four-beat treble exercise | 0.005064 |
| Muse Image 2 | Postcard, mural or stickers / print plus cover | 0.010000 / 0.020000 |
| ElevenLabs Sound Effects v3 | Woodblock countdown | 0.006000 |
| VEED Clean Audio and ElevenLabs Scribe v3 | Kitchen, cleaner price only | 0.013750 |

All trials together reported **$0.441411**. Audio prices were incomplete. The observed balance changes across the run windows added up to about **$0.442**, including about $0.051 for voice and $0.041 for effects. Those windows can include other activity. The two totals are alternative views of the same spending. Prices can change.

We checked availability against the NanoGPT [chat](https://nano-gpt.com/api/v1/models?detailed=true), [image](https://nano-gpt.com/api/v1/image-models) and [audio](https://nano-gpt.com/api/v1/audio-models) catalogs on 26 December 2026. The selected image and chat entries carried dates from 17 to 24 December. The audio catalog gave its entries a shared timestamp, so we used the available version names and tested them directly.

## Recheck the work

Each recipe has a task-specific scorer or measurement script. The comparisons use saved answers, known inputs, geometric checks or manual observations. We tried an alternate input on each selected graph. When a new input exposed a problem and we tuned again, we used another fresh example for the final check. Most combinations were tried once.

From the repository root, Python 3.11 or newer can check the trial counts, costs and graph fingerprints without a model or a key.

```sh
python3 evidence/2026-12-26/recheck.py --ledger-only
```

For the saved media and answers, install FFmpeg and use a Python virtual environment. The optional `--ocr` flag also requires Tesseract with English data.

```sh
python3 -m pip install "Pillow>=11.3" numpy scipy
python3 evidence/2026-12-26/recheck.py
```

The last command prints the losing results too. “Missed target” is expected for the ferry. Check words, motifs, listening quality and the strength of an illusion yourself. The log’s `graph_sha256` covers stored defaults, model settings, prompts and wires. It ignores canvas placement, names and notes. Input files and text overrides vary across trials. A blank price means the runner supplied no amount.

[All workflows](../../README.md) · [First 16 archived exercises](../../experiments/model-checks/README.md#first-review--16-exercises) · [Second round](second-pass/README.md) · [Curation notes](../../CURATION.md)
