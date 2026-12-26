# Curation notes

[Browse current workflows](README.md) or [see saved results](https://nanoodle.com/examples/gallery/). The entries below record decisions and observations from the dates shown. Old names, prices and membership can differ from the current catalog.

## 26 December 2026

[All 161 workflows ranked, weakest first](evidence/2026-12-26/ranking/README.md) records what worked, what failed and what was worth playing again before the second pass. [Download the scores](evidence/2026-12-26/ranking/ranking.csv) to sort by fun, usefulness, originality or how well the workflow delivers.

The collection now has 161 active workflows. [Twelve reworked recipes](evidence/2026-12-26/README.md) put the user in charge of an image, a decision or a game. Each has an example you can inspect without spending credit. We compared versions on the same task, tried fresh inputs and kept the failed attempts in the trial records. Measures such as wrong labels, mistimed echoes and missing tiles matter more here than a model’s own rating.

The [16 archived model checks](experiments/model-checks/README.md) ask a model to draw a preset answer and inspect its own work. They belong together as evaluation examples. Their original graphs, observations and seven offline simulations remain available. The main collection now has 161 workflows.

## 12 December 2026

Every entry has a task, an editable input and a check a person can perform. The compact index links to the editor and to a recipe with the complete graph. Longer notes and captured runs remain available as historical evidence. The browser checks exercise opening and inspecting workflows. They do not measure a new generation’s quality or cost.

### Checking a revision

A full run can request a second image, video, reading or music track even
when the first result passes. [Trace the rating and the revision](docs/check-a-revision.md)
to see which connections matter. Each recipe with this warning has an
independent rating that ends a branch. The check follows the original work
into both branches. It excludes workflows with a gate and views drawn in
parallel. [The test](test/readability.test.mjs) checks the warning against the
saved graph. It cannot certify a model’s score or predict a future price.

### Practice with saved files

Five local exercises let readers finish an edit without buying model access or uploading a private clip. The source media comes from published demonstrations. Creating that source material involved paid models. Repeating the edits below in the browser or with FFmpeg does not call them.

| Exercise | What to check on the sample | What changed on the second run |
| --- | --- | --- |
| [Join two shots](recipes/join-two-shots.md) | Two train views keep their sound through the cut. The result has 245 frames. | Reversing the cameras changes the width from 848 to 864 pixels. |
| [Score three scenes](recipes/score-three-scenes.md) | The music continues across two cuts. Trimming skips the first frame of winter and autumn for a total of 361. | Three replacement shots give 364 frames with sound through the last second. |
| [Repeat a soundtrack](recipes/loop-a-soundtrack.md) | The rain plays through all 124 frames of the window loop. | A longer 241-frame clip keeps its full duration and ends with sound. |
| [Inspect four frames](recipes/inspect-four-frames.md) | The four stills show the lighthouse, wave, paw and beam at 2.5-second intervals. | A different video gives four new stills. |
| [Save a sound bite](recipes/save-a-sound-bite.md) | The WAV starts one second in and lasts three seconds. | Starting at 1.6 seconds and keeping 4.4 captures the whole sentence. Changing the source also changes the audio. |

[Browser checks](https://github.com/nanoodlecom/nanoodle/blob/main/scripts/smoke-practice.mjs) use the original files. [Command-line checks](https://github.com/nanoodlecom/nanoodle/blob/main/scripts/smoke-workflow-cli.mjs) run both inputs in JavaScript and Python, count the results and decode the audio. A real-time browser recorder may vary in timing. Check frame counts with the command-line tools when the cut must be exact.

### Model reviews

The [barcode exercise](recipes/barcode-check.md) is a useful counterexample to a model grading its own work. In the [recorded run](graphs/barcode-check.NOTE.txt), the model reported success twice. The independent decoder could read the control but could not read either generated image. The [offline barcode check](test/validate_barcode.py) exercises the number rules with supplied answers. Scan the actual label to judge a new result.

## 30 October 2026

Three Subnano workflows join the collection, bringing it to fourteen. Each one passes a real artifact from one model call to the next: a generated song drives a music-video model, a vision model's timed brief shapes a score, and a generated raster becomes an editable vector.

Two candidates are held back. `new-angle-same-take` feeds Grok's relative same-site video URL into frame extraction and H3 without provider auth, the same chaining gap as nanoodle#756. `director-picks-the-model` lets each Decide node route a shot to Grok Imagine, whose relative content URL would then feed Combine through that same unauthenticated fetch. Removing Grok from its Decide options would change the four-model choice the saved run actually decided between, so that run would no longer be evidence for the graph. Both wait for the content-URL fix.

**Content-URL audit of the three that ship:** none uses Grok, and no relative `/api/...` content URL feeds another node. In the saved runs, song-to-music-video's song and video outputs and composer-watches-your-film's H3 clip and scores are absolute CDN URLs. sketch-to-svg passes a FLUX image to Ideogram Vector.

| Addition | What each handoff contributes | What the selected run actually shows |
| --- | --- | --- |
| `song-to-music-video` | GLM writes lyrics, MiniMax Music 2.6 sings them, Trim keeps 15 seconds, FLUX.3 Klein paints the performer, and `music-video-generator` animates that performer to the trimmed song. Soundtrack restores the original audio. | Run on 2026-10-21 ($0.611). MiniMax ignored `duration: 15` and returned 33.3 seconds; Trim saved about $0.55 of video cost. The 15-second, 832×464 video shows the tin robot swaying, with its mouth moving once the vocal starts at 8 seconds. The cut is an 8-second intro plus the verse, so the chorus is not in the video. The watering-can mic and wind-up gear were dropped, lip-sync is loose, beat-synced cuts were not verified, and the audio ends abruptly. [Music video](https://media.nanoodle.com/subnano/2026-10-21-song-to-music-video/music-video.mp4). |
| `composer-watches-your-film` | H3 films a 10-second clip, and ten extracted frames go to Elorian Glimpse, which writes a second-by-second composer's brief. ElevenLabs Music scores that brief, and Soundtrack puts the score under the clip. | Run on 2026-10-25 ($0.468, including a blind text-only control score on the same clip). Glimpse's cues land within about 0.5 seconds of the real events. The fitted score holds through the lantern rise, while the blind score fades out before it. ElevenLabs ignored `duration: 10` and returned 19 seconds, so the fitted cue is cut off abruptly. The requested hush at 3 seconds did not happen, the swell is mild, the opening is not D minor, and the instruments were not verified by ear. Glimpse sees 1 fps stills, not motion or sound. [Fitted](https://media.nanoodle.com/subnano/2026-10-25-composer-watches-your-film/film-with-fitted-score.mp4) · [blind](https://media.nanoodle.com/subnano/2026-10-25-composer-watches-your-film/film-with-blind-score.mp4). |
| `sketch-to-svg` | FLUX.3 Klein paints a sticker from one brief, and Ideogram Vector (`vector_operation: "convert"`, blank prompt) converts that actual raster into an SVG. | Run on 2026-10-29 ($0.179 per run). The output is a 35 KB SVG with 122 paths and no embedded raster; at 8× zoom it stays crisp while the PNG softens. The brief asked for four flat colours, but FLUX added shading and a sticker border, and the vector kept them (about 25 fills and 5 gradients). The background is not transparent, and there is a small tracing notch at one eye. The run needed local nanoodle-js patches for a blank Edit prompt, `modelOpts` and the SVG MIME type. [SVG](https://media.nanoodle.com/subnano/2026-10-29-sketch-to-svg/dragon.svg). |

**Alternate-input evidence (added 30 October 2026).** Each of the three now has one alternate run: the same graph, with a materially different input, run once with nanoodle-js. The acceptance criteria were written down before any output was opened, and every frame and image was checked (all SFW). The criteria are short versions of each run's `criteria.md`.

| Workflow | Alternate input | Criteria written before inspecting | Result | Cost | Hosted |
| --- | --- | --- | --- | --- | --- |
| `song-to-music-video` | A slow 72 bpm acoustic folk lullaby sung by a painterly grey owl in a blue scarf on a foggy lighthouse. The two text inputs changed, and so did the song style prompt and the video direction prompt; the gallery lists all four. | Lyrics have a verse and chorus on the theme; the song keeps the lyrics and genre; the same owl appears across the video and moves to the song; audio and video lengths match; the trim caps the video bill; SFW. | **Partial.** Pass: lyric shape; all four lyric lines can be heard in the full song; 71.8 bpm and a softer timbre than the default; owl, scarf and eyes hold across the video, and the beak and wings move; lengths are 15.0 s and 14.98 s; the 15 s trim held. Fail: MiniMax again returned about 52 s, not 15, and the trim starts at 0 s, so the video carries only the hummed intro and the first two words of the verse. Other flaws: the look drifts from painterly to more 3D, an unrequested microphone stand appears in the last 3 s, and the light beam comes from the side of the tower. | $0.611 | [video](https://media.nanoodle.com/subnano/2026-10-30-alt-song-to-music-video/music-video.mp4) · [song](https://media.nanoodle.com/subnano/2026-10-30-alt-song-to-music-video/song-full.mp3) · [performer](https://media.nanoodle.com/subnano/2026-10-30-alt-song-to-music-video/performer-flux3-klein.jpg) · [graph](https://media.nanoodle.com/subnano/2026-10-30-alt-song-to-music-video/graph.json) |
| `composer-watches-your-film` | A curving chain of coloured dominoes on a sunny kitchen table that should end by knocking over a small silver bell, with a matching blind brief. Only the `Shot` and `Blind brief` text inputs changed. | The film shows the chain and the bell last, with no hands; the brief describes the frames actually on screen; the fitted score follows the brief's tempo and events and fits better than the blind score; both are instrumental and about 10 s; SFW. | **Partial.** The film fails the prompt: the front row knocks the bell over at about 3–4 s, the back row stays standing, and a second bell later appears at the right edge. Pass: the brief describes what is actually on screen (bell at 4 s, rolling until 6 s, still by 7 s) at 112 bpm. The fitted score measures 112 bpm, with a hit near 4 s and a swell near 6.5 s, but it is loud from 0 s although the brief asked for sparse. The blind score builds steadily at about 117 bpm and fades at 8 s, unrelated to the on-screen events. Both are instrumental, and both muxed films run 10.0–10.1 s. | $0.468 | [fitted](https://media.nanoodle.com/subnano/2026-10-30-alt-composer-watches-your-film/film-with-fitted-score.mp4) · [blind](https://media.nanoodle.com/subnano/2026-10-30-alt-composer-watches-your-film/film-with-blind-score.mp4) · [silent](https://media.nanoodle.com/subnano/2026-10-30-alt-composer-watches-your-film/film-silent.mp4) · [brief](https://media.nanoodle.com/subnano/2026-10-30-alt-composer-watches-your-film/composer-brief.txt) · [graph](https://media.nanoodle.com/subnano/2026-10-30-alt-composer-watches-your-film/graph.json) |
| `sketch-to-svg` | A round camping badge with a pine tree, an orange tent and the word CAMP. Only the `Sticker concept` text changed. | A valid SVG with no embedded raster; CAMP is legible and spelled correctly; crisp at 8×; few flat fills and no gradients; matches the raster; the circle is round within 3%; SFW. | **Partial (within-tolerance fail).** 16 paths, 8 flat fills, no gradients, no `<image>`; CAMP is correct and crisp at 8×; the layout matches the raster. The circle is 3.3% taller than it is wide (the SVG ring measures 805×830, and the render and FLUX raster are both 791×818 px), so it misses the 3% criterion. CAMP is barely curved, and the tent uses two orange tones. | $0.179 | [SVG](https://media.nanoodle.com/subnano/2026-10-30-alt-sketch-to-svg/camp.svg) · [raster](https://media.nanoodle.com/subnano/2026-10-30-alt-sketch-to-svg/raster.png) · [8× zoom](https://media.nanoodle.com/subnano/2026-10-30-alt-sketch-to-svg/zoom-8x-compare.png) · [graph](https://media.nanoodle.com/subnano/2026-10-30-alt-sketch-to-svg/graph.json) |

The three alternate runs cost **$1.258** in generation. Whisper transcription checks on the songs and scores cost about $0.005 more, and the narrated Updates clip cost about $0.025, for about $1.29 in total. These charges were paid with a NanoGPT account key. The alternates also appear on the nanoodle gallery as "Another run" variants of each card.

**Creator ad: alternate-input record (added 30 October 2026).** `creator-ad` ("A creator ad for your product", [nanoodle#779](https://github.com/nanoodlecom/nanoodle/pull/779)) is a nanoodle gallery workflow. Its graph lives in the nanoodle gallery (`examples/gallery/creator-ad/`) and is not one of the graphs in this collection. Muse paints a product and an invented creator, Muse Edit puts the product in her or his hand, GLM 5.3 Flash writes a short script from a product brief, MiniMax Speech reads it, and LongCat Avatar 1.5 lip-syncs the selfie frame to the voice at 480p. Inspired by [@teddarling's AI Creator Lab post](https://x.com/teddarling/status/2116187911850701017). No media from that post is used.

| Workflow | Alternate input | Criteria | Result | Cost | Hosted |
| --- | --- | --- | --- | --- | --- |
| `creator-ad` | A sage-green bamboo-fibre lunchbox held by an invented woodworker in his sixties in his workshop, with a lunchbox brief and a relaxed delivery. The text inputs changed, the "hold the product" instruction was adapted, and the voice went from Lively_Girl to Patient_Man; the gallery lists each change. | The brief's own targets: a spoken ad of about 10 s that uses the brief's four claims (keeps food warm about 4 h, leak-proof, dishwasher-safe, bamboo fibre); the product stays the same in his hand; lip sync follows the voice; SFW. No separate `criteria.md` was written for this run. | **Partial.** The ad runs 11.2 s against the ~10 s brief (28 words, billed as 12 s). It speaks two of the four claims (warm about 4 h and leak-proof) and drops dishwasher-safe and bamboo fibre. Lip sync follows the voice, and the lunchbox stays stable. All 280 frames were checked and are SFW. | $0.53 ($0.529 by balance; the original gallery run was $0.614) | [ad](https://media.nanoodle.com/subnano/2026-10-30-alt-creator-ad/ad-video.mp4) · [voice](https://media.nanoodle.com/subnano/2026-10-30-alt-creator-ad/voice-audio.mp3) · [frame](https://media.nanoodle.com/subnano/2026-10-30-alt-creator-ad/mix-image.webp) · [contact sheet](https://media.nanoodle.com/subnano/2026-10-30-alt-creator-ad/contact-sheet-2fps.jpg) · [graph](https://media.nanoodle.com/subnano/2026-10-30-alt-creator-ad/graph.json) |

The run was paid with a NanoGPT account key: Muse ×3 $0.033, GLM $0.0002, MiniMax Speech about $0.0145, and LongCat $0.4814 for 12 billable seconds. All media is under `media.nanoodle.com/subnano/2026-10-30-alt-creator-ad/`.

These graphs are the gallery's current runnable workflows, with comment nodes sized to their text. All costs are historical NanoGPT charges on one account, not a price promise. `npm test` checks structural parity only.

---

# Gallery curation — 12 September 2026

The collection now has eight workflows: the five retained on 10 September and two creative compositions that pass real artifacts between different models (Pocket mystery was dropped as slop). The earlier cull was intentional. A different model name, an extra prompt writer, or another fictional setting does not earn a card. These additions earn attention through what their connections produce: a scene continues through critique and repair, and a miniature acquires motion and sound.

| Addition | What each handoff contributes | What the selected runs actually show |
| --- | --- | --- |
| `storyboard-relay` | Muse creates the opening; Nano Banana stages a new event from that image; Gemini compares both frames; Muse Edit uses the actual draft, opening and critique for one fixed repair; a fresh Gemini call inspects the repaired pixels. | The orbital repair removes a duplicated plant and improves the planting pose, while the background hatch still appears closed. The crab repair restores the spool and pink sky, but the kite's bow count and placement remain wrong. Opening, draft, repaired frame and final notes stay visible. The graph demonstrates a useful but imperfect revision; it does not claim automatic approval or a conditional retry loop. [Results and review](evidence/README.md#storyboard-relay). |
| `tiny-world-film` | Muse makes the miniature; Wan animates the actual still; Mirelo receives the generated video and adds foley from what happened in it. The silent animation is retained as an intermediate by the capture harness. | Both selected films are five-second H.264 video at 832×480 with AAC audio. Visual inspection and sampled frames show the intended miniature motion; the moth's orange underside drifts from its intended material. Two model-assisted audio reviews describe fitting sounds without speech or music. These are not human listening sign-off, precise synchronization measurements, or seamless-loop proof. [Results and review](evidence/README.md#tiny-world-film). |

The acceptance criteria remain inspectable rather than numerical: compare the storyboard's actual draft and repaired image against the requested state changes; watch and listen to the silent and sounded films. A remaining flaw stays in the notes and artifacts. Featuring these compositions does not mean every requested detail passed.

Four selected final runs (storyboard-relay and tiny-world-film, default + alternate) are identified in [selection.json](evidence/selection.json). Their graph snapshots match the runnable sources, and those runs completed without execution or capture errors. Pocket mystery evidence remains archived but is no longer a catalog card. Earlier runs remain as evidence, including the duplicated-seedling draft, ambiguous mystery clue, capture-array error, and removed invalid single-input Combine leaf. Only the final two film graph sinks are advertised: First frame and Film with foley; the silent take is an intermediate.

Thirteen generation attempts reported **$1.02045160**. Two model-assisted audio reviews reported another **$0.00216386**, for **$1.02261546 total** (about $1.02). These are observed account-specific charges for this exploration, including unsuccessful attempts, not a future price or spend cap. The raw records retain the available precision. The selected cases and review methods are documented in the [evidence index](evidence/README.md); [the exploration report](docs/examples-rebuild-2026-09-12.md) explains the historical decisions and ingredients worth recovering later.

Tiny world film uses three model calls; Storyboard relay uses five because a real draft flaw justified one repair and the revised pixels needed a fresh review. Existing graph, share-link and recipe checks establish structural parity, while actual sample inspection supports the specific observations above. No outsider adoption, universal quality score, or current MCP deployment parity is inferred from these local runs.

---

# Gallery curation — 10 September 2026

Keep five workflows. Each earns its place through a useful dependency or comparison between model calls. A text input wired to an image model, an extra prompt-writing call, or a different model name does not by itself make a gallery example. Node count is not the bar: the connection must do work someone needs.

| Workflow | Why the connection matters | What to inspect |
| --- | --- | --- |
| `character-sprites` | A generated reference constrains the subsequent parts image. The companion skill extracts those parts and builds animation frames locally. | Reference and parts agree; joints and movement remain readable. The graph produces artwork, while the skill handles animation and a coding agent supplies the game. |
| `image-model-arena` | One brief fans out to four image models for a controlled comparison. | Exact heading and footer, one wheel, two recognizable tire levers, composition and palette. Keep weaker results visible; this is a task-specific comparison, not a universal ranking. |
| `photo-to-video` | The generated image becomes the first frame for a separately directed motion step. | The mug, notebook and desk remain stable while steam moves. Changing the still and motion briefs should change the scene and movement. A seamless loop is not promised. |
| `sing` | The idea and preferred bands drive lyrics, then an arrangement matched to those lyrics. A third text stage names choices that would clash; arrangement and exclusions meet in the music prompt, with lyrics wired separately. | Change the idea or references and inspect the resulting words and musical direction. Listen for the hook, groove and vocal delivery. Exact structure and duration are not guaranteed. |
| `talking-avatar` | Portrait and speech branches feed a lipsync step that needs both. | Presenter identity, script accuracy, pronunciation and mouth timing. Keep the face unobstructed, match appearance to the selected voice, and use a short script. |

The other 37 catalog graphs and their recipes were removed. Their code remains in git history. Single-call wrappers, repeated radio scenes, decorative controls, cover-only claims and detector-score marketing do not earn a place on this shelf. Existing experimental projects are separate from the public catalog.

## Samples and runnable graphs

The [sample gallery](https://nanoodle.com/examples/gallery/) distinguishes original sampled graphs from current runnable graphs. Preserve the actual input, model and output together; never rewrite an old sample's graph to match a new cover or theme.

- **Image comparison:** restore the bicycle-workshop brief from the saved 5 September run. That run used Muse, Krea, Grok and Recraft and reported $0.118. Its requested lettering survived in all four images; tool shapes varied. The current graph uses GPT Image 2.5 Flare in contender 2's slot. The replacement has no saved comparison result, so the Krea image and historical price are not evidence for the current four-model run.
- **Still to short clip:** restore the tea-mug and steam briefs from the saved 5 September run, which reported $0.21. The graph uses the regular `minimax-h3-singularity/image-to-video` model (it replaced `minimax-h3/image-to-video-spicy` after a 2026-10-23 run injected unrequested bare legs into the scene; the re-run on the regular model was SFW across all 124 frames, $0.261). Review covered sampled frames, not proof of a seamless loop.
- **Spoken introduction:** restore the museum-guide portrait and workshop script from the saved 5 September run. It reported at least $0.28; some provider prices were omitted. The current graph uses `longcat-avatar-1.5`, while the original sampled graph records the old alias. Historical review covered sampled frames and a model-assisted audio transcription; precise lipsync timing remains for playback judgment. Generation took several minutes.
- **Sing:** recover the singularity/trip-hop idea and preferred-band controls from `c3d975b`, before `5fc0a33` flattened the workflow. The arrangement uses the finished lyrics; the avoid-list uses that actual arrangement. Both style outputs are joined into the supported music prompt. Restore MiniMax Music 3, used by the richer workflow before the Mureka refresh, with a new 10 September run and matching lyrics, arrangement and avoid-list. The provider reported $0.15 for music and $0 for the three text calls on this account; other accounts may pay for those text calls. The music step was rerun with an explicit `prompt` after aligning the transports with the provider contract, reusing the generated text stages. The selected recording preserves the chorus and a breathy female vocal. Model-assisted listening called it lo-fi alternative pop; the sample discloses that drift from the requested trip-hop style. The saved result records its own inputs, models and cost.
- **Sing, 12 November 2026:** the music step is Mureka 9.5 (`mureka-ai/mureka-v9.5/generate-song`) in place of MiniMax Music 3, at the owner's request; the three text stages, the wiring and the default inputs are unchanged. NanoGPT lists it at $0.225 per song against $0.15, so a run costs about $0.23. One run of this exact graph with its default inputs on 12 November reported $0.2252 and returned a song of about four minutes in under two minutes. Mureka takes no length setting. The gallery sample linked from the README is still the earlier MiniMax Music 3 recording; it has not been replaced.
- **Game character kit:** retain the existing character graph and [Iron Verdict](https://nanoodle.com/examples/iron-verdict/) worked example. The published result combines generated art, local rigging and agent-written game code. It does not imply the graph alone makes a game.

All prices above describe historical observations. Check the current estimate before a new run. The initial cull made no new paid model calls. The Sing restoration made fresh runs and records the selected sample separately from historical outputs.

## Repository checks

README share links and headless recipes are generated from the five committed graphs. `npm test` checks their round trips, source parity and input contracts. These structural checks do not establish model availability or output quality; changes to a model or input need their own execution evidence.

## Recover ideas lost during MCP cleanup

The browser gallery is a curated collection of workflows, not a mirror of whichever tools fit the hosted MCP transport. An MCP limitation is a reason to qualify availability, not to delete the idea. As checked on 10 September, the live MCP server still served thirteen snapshots from `5fc0a33`, including an already-flattened Sing; it was not serving this repository's current five graphs.

| Idea | Recovery source | What needs checking before featuring it |
| --- | --- | --- |
| Auto-dub / translated voiceover | [`9d0cc04^`](https://github.com/nanoodlecom/awesome-noodles/commit/9d0cc04), `graphs/auto-dub.noodle-graph.json` | Original video → extract speech → transcribe → translate → speech → replace soundtrack. Both headless runtimes currently cut the video short when the new speech is shorter. Preserve the video duration and pad silence first; this workflow does not align lips or sentence timing. |
| Photo → spoken poem | [`b4fbc0d^`](https://github.com/nanoodlecom/awesome-noodles/commit/b4fbc0d), `graphs/see-think-speak.noodle-graph.json` | Vision → four-line poem → speech. Removed after a keyless Kokoro payment failure. Refresh the model IDs and save a real BYO-key result before promotion. |
| Voice memo → notes | Same revision, `graphs/voice-memo-to-notes.noodle-graph.json` | Transcription → summary and actions. Removed for hosted transcription upload constraints; verify today's upload and payment paths separately. |

The Auto-dub removal explicitly intended to keep it on the website. Site commit [`e4f4adb`](https://github.com/nanoodlecom/nanoodle/commit/e4f4adb) then tied the gallery to the smaller MCP catalog and removed it there too. Those losses predate the September cull.

A concrete Auto-dub reproduction uses `nanoodle-js/tests/fixtures/media/clipA.mp4` (one second), a 0.35-second replacement WAV, and `muxSoundtrack(video, audio, false)`. The current headless output lasts 0.35 seconds; the browser retains approximately one second with trailing silence. Repair the non-looping `-shortest` branches in `nanoodle-js/src/local-media.mjs` and `nanoodle-py/src/nanoodle/local_media.py`, with duration and silence assertions. Embedded app preview also lacks multipart transcription support; editor and standalone execution need separate validation.

## Catalog prune — 12 November 2026

Owner decision, 2026-11-12: at forty workflows the catalog had too many re-skins of one experiment — a plan with exact counts, a render, a recount, and the same verdict ("placement exact, counts drifted"). The catalog is pruned to the thirteen workflows whose mechanism is distinct, or whose audit catches a failure that matters:

adetailer-finisher, bar-chart-audit, bookshelf-next-read, composer-watches-your-film, fridge-to-feast, haircut-preview, humanize-comment, idea-to-3d-model, menu-to-plate, metro-map-audit, pet-portrait-studio, photo-to-scene-mesh, storyboard-relay.

Removed (27): aquarium-stocking-audit, bento-box-audit, bouquet-recipe-audit, cake-decoration-audit, character-sprites, closet-capsule-audit, floor-plan-audit, garden-bed-audit, image-model-arena, mix-the-references, mural-wall-audit, neon-shrine-duel, pack-the-bag-checked, photo-to-video, plant-doctor, rain-window-loop, regional-inpaint-passes, room-makeover-audit, sing, sketch-to-svg, sneaker-colorway-audit, song-to-music-video, star-system-audit, talking-avatar, tattoo-placement-audit, terrarium-build-audit, tiny-world-film. Their graphs, notes and recipes are removed from the catalog; they remain in git history and can be restored individually. The evidence archive is unchanged.

Same change: the eight kept graphs that pinned the retired `perplexity/pplx-decider-v1.1-27b` now pin `perplexity/pplx-decider-v1.2` — v1.2 was proven live in the star-system run of 2026-11-12 and is spot-checked again on bar-chart-audit and fridge-to-feast in this change. Share links and recipes regenerated. The capture-example test fixture moves from tiny-world-film to storyboard-relay, and the composition checker now covers storyboard-relay only.
