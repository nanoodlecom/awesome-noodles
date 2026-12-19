# Run a workflow from a terminal

Each [workflow](../README.md) has a recipe with its inputs, a result check and two ways to run it. Choose **one** command per step. The examples assume your terminal is at the root of a local copy of this repository.

The **Wiring diagram** in each recipe uses the same numbers as the step and result tables. The arrows name the output types. See [the soundtrack recipe](loop-a-soundtrack.md) for a three-step example.

For examples with model steps, read **Check the result** first. The observations come from earlier runs. The linked notes give the context. Prompts, prices and results can change.

1. [Set up one runner](#current-runners). Skip this if your runner already offers the options in your recipe.
2. Open a recipe and try `inspect`. Once installed, the runner reads the file offline without a key. Review the prompts, models and file inputs.
3. The [local video edits](#local-video-editing) run without a key. Install FFmpeg, including ffprobe. For model steps, set `NANOGPT_API_KEY` in your environment. Each model run can spend balance. Use media you have permission to send to the provider. Keep keys out of graphs, shell history and version control.

[Compare the five sample edits](https://nanoodle.com/guide/local-edits). Try one change in each recipe and save the second version in a new folder.

### Change a prompt

Open **Try the edit from step 1 in the terminal** in a recipe that uses text. Copy each full prompt into the file named above it and edit the file. Add the listed options together before `--out`. Keep any photo, audio or video inputs in the command.

- In the [tile example](rewrite-check.md#use-the-terminal), the same reading instructions go to both pictures. Edit `input.txt` once and pass it to both readers.
- In the [sale poster](one-photo-whole-campaign.md#use-the-terminal), the three edits have different jobs. Update the product and label in all three files.

To keep the first results, change `--out ./out` to `--out ./second`. Running a model again can incur another charge.

### Current runners

Choose **one** of the versions tested with these recipes. The first download needs internet access. Older packages can miss a picture under review, save just the first still or cut a soundtrack short.

**[JavaScript](https://github.com/nanoodlecom/nanoodle-js)** — Use a current Node.js 24 release. Run this in your copy of awesome-noodles.

```sh
npm install --no-save https://github.com/nanoodlecom/nanoodle-js/archive/107843f7fc602d416bb07bdec993fb623b7eb4e1.tar.gz
```

**[Python](https://github.com/nanoodlecom/nanoodle-py)** — Use Python 3.11 or newer. Activate a fresh virtual environment first.

```sh
python -m pip install https://github.com/nanoodlecom/nanoodle-py/archive/14b21d1c2124b00f1004442dc03ba31160ed1737.tar.gz
```

Try `npx nanoodle --help` or `nanoodle-py run --help`. Look for `--save-step` to keep drafts, pictures and recordings that another step reviews. For video work, also look for `--video-models`. The version number alone may be the same as an older package.

[Command guide](https://nanoodle.com/guide/run-headless) · [MCP](https://github.com/nanoodlecom/nanoodle-mcp) · [GitHub Action](https://github.com/nanoodlecom/run-noodle-action)

## Local video editing

| Recipe | First input to edit | What you need |
| --- | --- | --- |
| [Join two shots in order](join-two-shots.md) | First shot | 2 videos |
| [Score three linked scenes](score-three-scenes.md) | Opening scene | 3 videos + audio |
| [Repeat a sound under a video](loop-a-soundtrack.md) | Video | 1 video + audio |
| [Inspect four moments in a video](inspect-four-frames.md) | Video | Your clip |
| [Save a short sound bite](save-a-sound-bite.md) | Video with sound | Your clip |
| [Reframe a clip for vertical](reframe-the-clip.md) | Scene brief | Sample text |
| [Extend a clip past its ending](extend-the-clip.md) | Scene brief | Sample text |
| [Cue the references](cue-the-references.md) | Reference 1 - the character | Sample text |
| [Hold the cast across the cuts](hold-the-cast.md) | Reference 1 - the character | Sample text |

## Photos and design

| Recipe | First input to edit | What you need |
| --- | --- | --- |
| [Widen a photo beyond its frame](expand-the-frame.md) | Your photo | Your photo |
| [Restore a damaged photo](restore-the-photo.md) | Damaged photo | Your photo |
| [Separate a photo into layers](photo-to-editable-layers.md) | Photo | Your photo |
| [Dress a portrait from references](edit-with-references.md) | Main photo | 4 images |
| [Try on a garment](try-it-on.md) | Person brief | Sample text |
| [Restyle a photo by its depth](depth-restyle.md) | Scene brief | Sample text |
| [Shrink and regrow a photo](shrink-and-regrow.md) | Scene brief | Sample text |
| [Edit a photo four turns in a row](edit-after-edit.md) | Starting scene | Sample text |
| [Make a sale poster](one-photo-whole-campaign.md) | Product photo | Your photo |
| [Move a product to a new scene](subject-anywhere.md) | Product photo | Your photo |
| [Retouch a portrait](adetailer-finisher.md) | Portrait | Your photo |
| [Preview a haircut](haircut-preview.md) | Portrait photo | Your photo |
| [Paint a pet portrait](pet-portrait-studio.md) | Pet photo | Your photo |
| [Borrow a color palette](palette-transplant.md) | Source scene brief | Sample text |
| [Recreate a photo from words](words-only-repaint.md) | Scene photo | Your photo |
| [Make a spot-the-difference puzzle](spot-the-difference.md) | Scene brief | Sample text |
| [Hide a word in objects](hidden-word.md) | Target word | Sample text |
| [Recast a face in a new scene](face-recast.md) | Person brief | Sample text |
| [Compile a scene from JSON](caption-compile.md) | Scene brief | Sample text |
| [Carve the painting into stone](relief-carve.md) | Scene brief | Sample text |
| [Follow the red pen marks](red-pen-edit.md) | Photo brief | Sample text |

## Everyday tasks

| Recipe | First input to edit | What you need |
| --- | --- | --- |
| [Cook from a fridge photo](fridge-to-feast.md) | Fridge photo | Your photo |
| [Preview a dish from a menu](menu-to-plate.md) | Menu photo | Your photo |
| [Pick a book from your shelf](bookshelf-next-read.md) | Shelf photo | Your photo |
| [Rewrite a reply](humanize-comment.md) | Draft | Sample text |
| [Check a bar chart](bar-chart-audit.md) | Chart brief | Sample text |
| [Check a transit map](metro-map-audit.md) | Metro brief | Sample text |

## Stories, motion and 3D

| Recipe | First input to edit | What you need |
| --- | --- | --- |
| [Continue a storyboard](storyboard-relay.md) | First scene | Sample text |
| [Turn a clip into a comic](clip-to-comic.md) | Clip | Your clip |
| [Animate one action](act-it-out.md) | Scene brief | Sample text |
| [Follow a hidden object](permanence-check.md) | First reading instructions | Sample text |
| [Retell a picture in words](relay-drift.md) | Seed scene | Sample text |
| [Turn an idea into a 3D model](idea-to-3d-model.md) | Object idea | Sample text |
| [Make a rigged character](character-to-rigged.md) | Character brief | Sample text |
| [View a photo as 3D points](photo-to-3d-splat.md) | Object photo | Your photo |
| [Make a textured 3D prop](photo-to-game-ready-mesh.md) | Object photo | Your photo |
| [Rebuild a scene from a photo](photo-to-scene-mesh.md) | Scene photo | Your photo |
| [Simplify a 3D mesh](mesh-diet.md) | Object photo | Your photo |
| [Make a photo speak](talking-photo.md) | Subject photo | Your photo |
| [Repaint the clip, keep the action](repaint-the-clip.md) | Restyle brief | Your clip |

## Sound, speech and music

| Recipe | First input to edit | What you need |
| --- | --- | --- |
| [Score a scene two ways](composer-watches-your-film.md) | Shot | Sample text |
| [Check a spoken announcement](say-it-back.md) | Announcement brief | Sample text |
| [Clean speech in a noisy clip](clean-voice-rescue.md) | Filming brief | Sample text |
| [Dub a clip into another language](dub-the-clip.md) | Your clip | Your clip |
| [Foley a silent clip](foley-the-clip.md) | Your clip | Your clip |
| [Change a song’s style](cover-version.md) | Song brief | Sample text |
| [Draw a scene from its sound](hear-it-paint-it.md) | Sound script | Sample text |
| [Turn a picture into music and back](paint-through-music.md) | Scene brief | Sample text |
| [Score a still image](score-the-still.md) | Scene brief | Sample text |
| [Listen for a chord](chord-check.md) | First reading instructions | Sample text |
| [Listen for three echoes](echo-check.md) | First reading instructions | Sample text |
| [Compare voice and emotion](feeling-check.md) | Listening instructions | Sample text |
| [Check a spoken rhyme](rhyme-check.md) | Poem setting | Sample text |
| [Read a melody from a score](sheet-music-check.md) | First reading instructions | Sample text |
| [Read my lips](read-my-lips.md) | Speaker brief | Sample text |
| [Caption the speaking clip](caption-the-clip.md) | Speaker brief | Sample text |

## Puzzles and games

| Recipe | First input to edit | What you need |
| --- | --- | --- |
| [Trace a maze](maze-solve-audit.md) | Maze theme | Sample text |
| [Check a 4×4 Sudoku](sudoku-check.md) | First review instructions | Sample text |
| [Solve a picture grid](nonogram-check.md) | First reading instructions | Sample text |
| [Place chess queens](queens-check.md) | First reading instructions | Sample text |
| [Find a knight’s moves](knight-check.md) | First reading instructions | Sample text |
| [Trace a double jump](checkers-check.md) | First reading instructions | Sample text |
| [Count neighboring mines](minesweeper-check.md) | First reading instructions | Sample text |
| [Score a code-breaking guess](mastermind-check.md) | First reading instructions | Sample text |
| [Check a grid of changing lights](lights-out-check.md) | First reading instructions | Sample text |
| [Connect matching dots](flow-check.md) | First reading instructions | Sample text |
| [Check a domino chain](domino-check.md) | First reading instructions | Sample text |
| [Color a map](map-colouring-check.md) | First reading instructions | Sample text |
| [Measure water with two jugs](jug-check.md) | First reading instructions | Sample text |
| [Move a stack of disks](hanoi-check.md) | First reading instructions | Sample text |
| [Plan a river crossing](river-check.md) | First reading instructions | Sample text |
| [Turn a cube and check the stickers](twist-check.md) | First reading instructions | Sample text |
| [Advance a grid one turn](life-check.md) | First reading instructions | Sample text |
| [Unfold a punched sheet](punch-check.md) | First reading instructions | Sample text |
| [Fold a paper cube](cube-net-check.md) | First review instructions | Sample text |
| [Fold a sheet twice and check the dots](fold-check.md) | First reading instructions | Sample text |
| [Check a mosaic one tile at a time](rewrite-check.md) | First reading instructions | Sample text |
| [Check each line in a binary search tree](bst-check.md) | Chart background | Sample text |
| [Find the cheapest route on a map](dijkstra-check.md) | Map background | Sample text |

## Words, symbols and codes

| Recipe | First input to edit | What you need |
| --- | --- | --- |
| [Build a word square](word-square-check.md) | First review instructions | Sample text |
| [Build a word ladder](ladder-check.md) | First reading instructions | Sample text |
| [Spell with element symbols](element-check.md) | First reading instructions | Sample text |
| [Decode a symbol cipher](pigpen-check.md) | First reading instructions | Sample text |
| [Write Roman numerals](roman-check.md) | First reading instructions | Sample text |
| [Read dots and dashes](morse-check.md) | First reading instructions | Sample text |
| [Decode a seven-bit message](hamming-check.md) | First reading instructions | Sample text |
| [Verify a check digit](luhn-check.md) | First reading instructions | Sample text |
| [Read a raised-dot word](braille-check.md) | Plaque setting | Sample text |
| [Read a handshape](fingerspell-check.md) | First reading instructions | Sample text |
| [Read flag positions](semaphore-check.md) | First reading instructions | Sample text |
| [Test a public sign](pictogram-check.md) | Venue | Sample text |
| [Draw a coat of arms](blazon-check.md) | First reading instructions | Sample text |
| [Sort a library shelf](dewey-check.md) | First reading instructions | Sample text |
| [Check a DNA tile diagram](dna-check.md) | First reading instructions | Sample text |
| [Inspect a fingerprint drawing](fingerprint-check.md) | First reading instructions | Sample text |
| [Can a scanner read the label?](barcode-check.md) | First reading instructions | Sample text |

## Numbers, time and notation

| Recipe | First input to edit | What you need |
| --- | --- | --- |
| [Add on an abacus](abacus-check.md) | First reading instructions | Sample text |
| [Solve a letter sum](alphametic-check.md) | First reading instructions | Sample text |
| [Trace a sorting network](sort-check.md) | First reading instructions | Sample text |
| [Sort objects into sets](venn-check.md) | First review instructions | Sample text |
| [Lay out a month](calendar-check.md) | First reading instructions | Sample text |
| [Read a clock face](clock-check.md) | First review instructions | Sample text |
| [Read a digital clock](segment-check.md) | First reading instructions | Sample text |
| [Check a guitar chord chart](fret-check.md) | First reading instructions | Sample text |

## Pictures that play tricks

| Recipe | First input to edit | What you need |
| --- | --- | --- |
| [Stretch a hidden word](anamorphosis-check.md) | First reading instructions | Sample text |
| [Flip a wireframe cube](bistable-check.md) | First impression prompt | Sample text |
| [Camouflage an animal](blend-check.md) | First search instructions | Sample text |
| [Draw an impossible triangle](impossible-loop-check.md) | First review instructions | Sample text |
| [Hide a number in color](ishihara-check.md) | First review instructions | Sample text |
| [Suggest a shape with gaps](kanizsa-check.md) | First impression prompt | Sample text |
| [Make a shape from empty space](negative-space-check.md) | Setting | Sample text |
| [Reveal a second word](red-reveal-check.md) | Poster setting | Sample text |
| [Read a picture at two sizes](squint-test.md) | Surface | Sample text |
| [Compare a stereo pair](stereo-check.md) | Setting | Sample text |
| [Separate words from ink colors](stroop-check.md) | Word reading instructions | Sample text |
| [Check the picture inside the frame](droste-check.md) | Setting | Sample text |

## Composition and illustration

| Recipe | First input to edit | What you need |
| --- | --- | --- |
| [Show the inside of an object](cutaway-check.md) | Subject setting | Sample text |
| [Take an object apart](exploded-check.md) | Setting | Sample text |
| [Compare front and back views](turnaround-check.md) | Setting | Sample text |
| [Show a change over time](metamorphosis-check.md) | Left panel instructions | Sample text |
| [Remove an object and its traces](vanish-check.md) | First reading instructions | Sample text |
| [Place the focus in a scene](focus-check.md) | Setting | Sample text |
| [Compare object sizes](scale-check.md) | Setting | Sample text |
| [Balance a stack of objects](stack-check.md) | Setting | Sample text |
| [Test a vanishing point](perspective-check.md) | Setting | Sample text |
| [Match a reflection](mirror-check.md) | Shore brief | Sample text |
| [Check the direction of shadows](shadow-check.md) | Scene | Sample text |
| [Make a shadow picture](shadow-play-check.md) | First review instructions | Sample text |
| [Compare water and rock detail](shutter-check.md) | First reading instructions | Sample text |
| [Freeze a moving ball](strobe-check.md) | First reading instructions | Sample text |

## Patterns and materials

| Recipe | First input to edit | What you need |
| --- | --- | --- |
| [Test a repeating tile](tile-check.md) | First review instructions | Sample text |
| [Trace a woven pattern](weave-check.md) | First review instructions | Sample text |
| [Reflect a pattern across a square](kaleidoscope-check.md) | First review instructions | Sample text |
| [Check a paint chart](paint-mix-check.md) | First review instructions | Sample text |
| [Show fluorescent colors](glow-check.md) | First reading instructions | Sample text |
| [Draw a heat map](thermal-check.md) | First review instructions | Sample text |
| [Layer liquids by density](settle-check.md) | First review instructions | Sample text |
| [Compare piles of material](repose-check.md) | First reading instructions | Sample text |
| [Read a tree’s rings](tree-ring-check.md) | First reading instructions | Sample text |
| [Count spirals in a flower](phyllotaxis-check.md) | First reading instructions | Sample text |
| [Trace a drawn knot](knot-check.md) | Tracing instructions | Sample text |
| [Split a texture into material maps](material-maps.md) | Material brief | Sample text |

## Science and diagrams

| Recipe | First input to edit | What you need |
| --- | --- | --- |
| [Balance a beam](balance-check.md) | First review instructions | Sample text |
| [Follow a Newton’s cradle](cradle-check.md) | First reading instructions | Sample text |
| [Follow a gear train](gear-check.md) | Start panel instructions | Sample text |
| [Trace a pulley system](pulley-check.md) | First reading instructions | Sample text |
| [Compare stretched springs](spring-check.md) | First reading instructions | Sample text |
| [Trace a ball in flight](trajectory-check.md) | First reading instructions | Sample text |
| [Trace a rolling wheel](cycloid-check.md) | First reading instructions | Sample text |
| [Compare floating objects](float-check.md) | First reading instructions | Sample text |
| [Compare connected water levels](level-check.md) | First review instructions | Sample text |
| [Compare liquid in narrow tubes](capillary-check.md) | First reading instructions | Sample text |
| [Track a spreading spot](diffusion-check.md) | First reading instructions | Sample text |
| [Draw a vibrating plate pattern](chladni-check.md) | First review instructions | Sample text |
| [Trace an oscilloscope curve](lissajous-check.md) | First reading instructions | Sample text |
| [Add two waveforms](superposition-check.md) | First reading instructions | Sample text |
| [Trace a circuit diagram](circuit-check.md) | First review instructions | Sample text |
| [Read color bands](resistor-check.md) | First reading instructions | Sample text |
| [Compare compass directions](field-check.md) | First review instructions | Sample text |
| [Compare light at a distance](falloff-check.md) | First reading instructions | Sample text |
| [Draw light bending in glass](refraction-check.md) | First review instructions | Sample text |
| [Check a lens diagram](lens-check.md) | First reading instructions | Sample text |
| [Split light with a prism](spectrum-check.md) | First reading instructions | Sample text |
| [Inspect a ball-and-stick model](molecule-check.md) | Model setting | Sample text |
| [Read a contour map](contour-check.md) | First reading instructions | Sample text |
| [Map a constellation](constellation-check.md) | First reading instructions | Sample text |
| [Light a crescent moon](moon-phase-check.md) | First reading instructions | Sample text |
| [Compare seasons in orbit](solstice-check.md) | First reading instructions | Sample text |
