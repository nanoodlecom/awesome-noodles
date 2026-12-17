# Awesome Noodles

Explore 174 editable [Nanoodle](https://nanoodle.com/) workflows. Each box does one job. A wire carries its result to another box.

[![Video and New sound both feed Video with sound.](brand/soundtrack.svg)](recipes/loop-a-soundtrack.md)

In [Repeat a sound under a video](recipes/loop-a-soundtrack.md), the cyan wire carries the video and the green wire carries the new audio. [See all five wire types](https://branding.nanoodle.com/noodles/).

- **First visit?** [Join two train shots](recipes/join-two-shots.md) or [animate a pixel fox](https://nanoodle.com/guide/examples/slice-3d) in your browser without a key. You can also [compare saved storyboard frames](evidence/README.md#storyboard-relay) or [try rewriting a short reply](recipes/humanize-comment.md).
- **Explore a workflow.** Open a title to see the canvas or a recipe to see its **Wiring diagram**. In **Outline**, expand a name to trace its wires or choose **Read text** to copy a prompt. “Sample text” means you can keep the supplied inputs.
- **Read a result before spending.** A recipe pairs an observation from a contributor’s notes with a check you can do yourself. In the [tree example](recipes/bst-check.md#check-the-result), all seven numbers are present but one missing line cuts off a branch.
- **Run with care.** Check **Details** for what a run involves and how to judge the result. Generating new results sends the relevant inputs to the provider and can spend NanoGPT balance. Review the models and estimate first. A model’s own review can miss mistakes.

[Five free edits with previews](https://nanoodle.com/guide/local-edits) · [Search all workflows](https://nanoodle.com/examples/library/) · [Run from a terminal](recipes/) · [Contribute](CONTRIBUTING.md) · [Curation notes](CURATION.md)

[Local video editing](#local-video-editing) · [Photos and design](#photos-and-design) · [Everyday tasks](#everyday-tasks) · [Stories, motion and 3D](#stories-motion-and-3d) · [Sound, speech and music](#sound-speech-and-music) · [Puzzles and games](#puzzles-and-games) · [Words, symbols and codes](#words-symbols-and-codes) · [Numbers, time and notation](#numbers-time-and-notation) · [Pictures that play tricks](#pictures-that-play-tricks) · [Composition and illustration](#composition-and-illustration) · [Patterns and materials](#patterns-and-materials) · [Science and diagrams](#science-and-diagrams)

## Local video editing

| Open in Nanoodle | What you’ll do | Start with | Files |
| --- | --- | --- | --- |
| [Join two shots in order](https://nanoodle.com/#library=join-two-shots) | Cut from one camera angle to another while keeping the sound from each shot. | 2 videos | [Recipe](recipes/join-two-shots.md) · [JSON](graphs/join-two-shots.noodle-graph.json) |
| [Score three linked scenes](https://nanoodle.com/#library=score-three-scenes) | Join three clips and play one piece of music over the whole sequence. | 3 videos + audio | [Recipe](recipes/score-three-scenes.md) · [JSON](graphs/score-three-scenes.noodle-graph.json) |
| [Repeat a sound under a video](https://nanoodle.com/#library=loop-a-soundtrack) | Replace a video’s sound with an audio track that repeats if it ends early. | 1 video + audio | [Recipe](recipes/loop-a-soundtrack.md) · [JSON](graphs/loop-a-soundtrack.noodle-graph.json) |
| [Inspect four moments in a video](https://nanoodle.com/#library=inspect-four-frames) | Save pictures at 0, 2.5, 5 and 7.5 seconds to see how a video changes. | Your clip | [Recipe](recipes/inspect-four-frames.md) · [JSON](graphs/inspect-four-frames.noodle-graph.json) |
| [Save a short sound bite](https://nanoodle.com/#library=save-a-sound-bite) | Extract a video’s audio, then save a three-second section as a WAV file. | Your clip | [Recipe](recipes/save-a-sound-bite.md) · [JSON](graphs/save-a-sound-bite.noodle-graph.json) |
| [Reframe a clip for vertical](https://nanoodle.com/#library=reframe-the-clip) | Describe a wide scene. A landscape clip is generated from it, reframed to vertical 9:16 following the action, then checked for which subjects and steps survived the narrower frame. | Sample text | [Recipe](recipes/reframe-the-clip.md) · [JSON](graphs/reframe-the-clip.noodle-graph.json) |
| [Extend a clip past its ending](https://nanoodle.com/#library=extend-the-clip) | Describe a scene, a first action and one next action. A first clip is generated, a specialist extend model continues it from its real final frame, then the seam is checked subject by subject. | Sample text | [Recipe](recipes/extend-the-clip.md) · [JSON](graphs/extend-the-clip.noodle-graph.json) |
| [Cue the references](https://nanoodle.com/#library=cue-the-references) | Paint a character, a prop and a setting as three separate stills, then cast them by address into one clip on a timeline - the setting alone first, the character entering with the prop, then raising it - and score every entrance against the script, repair the prompt and film it again. | Sample text | [Recipe](recipes/cue-the-references.md) · [JSON](graphs/cue-the-references.noodle-graph.json) |
| [Hold the cast across the cuts](https://nanoodle.com/#library=hold-the-cast) | Paint a character and a setting as two stills, then film them in one 12-second pass as three shots joined by hard cuts - a wide shot, a close-up, a medium shot - and score whether the same actor and the same place survived every cut, repair the prompt and film it again. | Sample text | [Recipe](recipes/hold-the-cast.md) · [JSON](graphs/hold-the-cast.noodle-graph.json) |

## Photos and design

| Open in Nanoodle | What you’ll do | Start with | Files |
| --- | --- | --- | --- |
| [Widen a photo beyond its frame](https://nanoodle.com/#library=expand-the-frame) | Expand a photo to a wide 16:9 frame, then check its subjects, lines and light survived the widening. | Your photo | [Recipe](recipes/expand-the-frame.md) · [JSON](graphs/expand-the-frame.noodle-graph.json) |
| [Restore a damaged photo](https://nanoodle.com/#library=restore-the-photo) | Repair a scan, then compare the repaired face with the original. | Your photo | [Recipe](recipes/restore-the-photo.md) · [JSON](graphs/restore-the-photo.noodle-graph.json) |
| [Separate a photo into layers](https://nanoodle.com/#library=photo-to-editable-layers) | Turn one picture into PNG layers you can move independently. | Your photo | [Recipe](recipes/photo-to-editable-layers.md) · [JSON](graphs/photo-to-editable-layers.noodle-graph.json) |
| [Dress a portrait from references](https://nanoodle.com/#library=edit-with-references) | Combine a portrait, outfit, accessory and companion in one picture. | 4 images | [Recipe](recipes/edit-with-references.md) · [JSON](graphs/edit-with-references.noodle-graph.json) |
| [Try on a garment](https://nanoodle.com/#library=try-it-on) | Describe a person and a garment. A specialist try-on model dresses the person, then the result is checked anchor by anchor and feature by feature. | Sample text | [Recipe](recipes/try-it-on.md) · [JSON](graphs/try-it-on.noodle-graph.json) |
| [Restyle a photo by its depth](https://nanoodle.com/#library=depth-restyle) | Describe a scene and a new look for it. A specialist depth model measures the scene's depth map, the repaint follows that map, and a second measurement checks every subject stayed in its depth band. | Sample text | [Recipe](recipes/depth-restyle.md) · [JSON](graphs/depth-restyle.noodle-graph.json) |
| [Shrink and regrow a photo](https://nanoodle.com/#library=shrink-and-regrow) | Describe a scene full of fine detail. The picture is shrunk to a 192-pixel thumbnail and a specialist upscaler enlarges it back, then each fine detail is checked for what survived, what was lost and what the upscaler invented. | Sample text | [Recipe](recipes/shrink-and-regrow.md) · [JSON](graphs/shrink-and-regrow.noodle-graph.json) |
| [Edit a photo four turns in a row](https://nanoodle.com/#library=edit-after-edit) | Describe a starting scene. It is painted once and then edited four times in a row - each turn adds or recolours exactly one thing and must change nothing else - while a blind reader inventories the picture after every turn, an auditor scores which turns are still standing at the end, and a repair edit restores whatever a later turn erased. | Sample text | [Recipe](recipes/edit-after-edit.md) · [JSON](graphs/edit-after-edit.noodle-graph.json) |
| [Make a sale poster](https://nanoodle.com/#library=one-photo-whole-campaign) | Change a product photo’s background, add props and set the offer text. | Your photo | [Recipe](recipes/one-photo-whole-campaign.md) · [JSON](graphs/one-photo-whole-campaign.noodle-graph.json) |
| [Move a product to a new scene](https://nanoodle.com/#library=subject-anywhere) | Cut out a product and put it into a scene you describe. | Your photo | [Recipe](recipes/subject-anywhere.md) · [JSON](graphs/subject-anywhere.noodle-graph.json) |
| [Retouch a portrait](https://nanoodle.com/#library=adetailer-finisher) | Inspect a portrait, make two rounds of edits and enlarge the chosen version. | Your photo | [Recipe](recipes/adetailer-finisher.md) · [JSON](graphs/adetailer-finisher.noodle-graph.json) |
| [Preview a haircut](https://nanoodle.com/#library=haircut-preview) | Try a new hairstyle on a portrait and compare the face before and after. | Your photo | [Recipe](recipes/haircut-preview.md) · [JSON](graphs/haircut-preview.noodle-graph.json) |
| [Paint a pet portrait](https://nanoodle.com/#library=pet-portrait-studio) | Turn a pet photo into a painting and compare the animal’s distinctive markings. | Your photo | [Recipe](recipes/pet-portrait-studio.md) · [JSON](graphs/pet-portrait-studio.noodle-graph.json) |
| [Borrow a color palette](https://nanoodle.com/#library=palette-transplant) | Paint two scenes and carry the first scene’s colors into the second. | Sample text | [Recipe](recipes/palette-transplant.md) · [JSON](graphs/palette-transplant.noodle-graph.json) |
| [Recreate a photo from words](https://nanoodle.com/#library=words-only-repaint) | Describe a photo, repaint it from the description alone and compare the results. | Your photo | [Recipe](recipes/words-only-repaint.md) · [JSON](graphs/words-only-repaint.noodle-graph.json) |
| [Make a spot-the-difference puzzle](https://nanoodle.com/#library=spot-the-difference) | Edit five details in one scene and ask a fresh reader to find them. | Sample text | [Recipe](recipes/spot-the-difference.md) · [JSON](graphs/spot-the-difference.noodle-graph.json) |
| [Hide a word in objects](https://nanoodle.com/#library=hidden-word) | Arrange objects so the first letters of their names spell a word. | Sample text | [Recipe](recipes/hidden-word.md) · [JSON](graphs/hidden-word.noodle-graph.json) |
| [Recast a face in a new scene](https://nanoodle.com/#library=face-recast) | Paint a portrait, then regenerate the same person from scratch in a scene you describe - no pixel of the original survives - and check the face anchor by anchor. | Sample text | [Recipe](recipes/face-recast.md) · [JSON](graphs/face-recast.noodle-graph.json) |
| [Compile a scene from JSON](https://nanoodle.com/#library=caption-compile) | Describe a scene. A compiler turns it into a structured JSON caption, a renderer that eats JSON paints from the data alone, a blind decompiler reads the picture back into the same schema, and the two documents are diffed field by field and repaired. | Sample text | [Recipe](recipes/caption-compile.md) · [JSON](graphs/caption-compile.noodle-graph.json) |
| [Carve the painting into stone](https://nanoodle.com/#library=relief-carve) | Describe a scene. It is painted in full colour, then carved into a pale limestone bas-relief - colour and texture destroyed on purpose - and a blind surveyor must recover every element from the stone by silhouette and carved depth alone. | Sample text | [Recipe](recipes/relief-carve.md) · [JSON](graphs/relief-carve.noodle-graph.json) |

## Everyday tasks

| Open in Nanoodle | What you’ll do | Start with | Files |
| --- | --- | --- | --- |
| [Cook from a fridge photo](https://nanoodle.com/#library=fridge-to-feast) | Read the visible ingredients and turn them into a recipe and a picture of the dish. | Your photo | [Recipe](recipes/fridge-to-feast.md) · [JSON](graphs/fridge-to-feast.noodle-graph.json) |
| [Preview a dish from a menu](https://nanoodle.com/#library=menu-to-plate) | Translate a photographed menu, pick a dish for a brief and picture the plate. | Your photo | [Recipe](recipes/menu-to-plate.md) · [JSON](graphs/menu-to-plate.noodle-graph.json) |
| [Pick a book from your shelf](https://nanoodle.com/#library=bookshelf-next-read) | Read the spines in a shelf photo and suggest one book to read next. | Your photo | [Recipe](recipes/bookshelf-next-read.md) · [JSON](graphs/bookshelf-next-read.noodle-graph.json) |
| [Rewrite a reply](https://nanoodle.com/#library=humanize-comment) | Give five writers the same draft and context, then compare their rewrites. | Sample text | [Recipe](recipes/humanize-comment.md) · [JSON](graphs/humanize-comment.noodle-graph.json) |
| [Check a bar chart](https://nanoodle.com/#library=bar-chart-audit) | Turn a short brief into a dataset, draw the bars and read their values back. | Sample text | [Recipe](recipes/bar-chart-audit.md) · [JSON](graphs/bar-chart-audit.noodle-graph.json) |
| [Check a transit map](https://nanoodle.com/#library=metro-map-audit) | Draw a two-line network and compare the stops with the route plan. | Sample text | [Recipe](recipes/metro-map-audit.md) · [JSON](graphs/metro-map-audit.noodle-graph.json) |

## Stories, motion and 3D

| Open in Nanoodle | What you’ll do | Start with | Files |
| --- | --- | --- | --- |
| [Continue a storyboard](https://nanoodle.com/#library=storyboard-relay) | Make two frames, review their continuity and revise the second frame. | Sample text | [Recipe](recipes/storyboard-relay.md) · [JSON](graphs/storyboard-relay.noodle-graph.json) |
| [Turn a clip into a comic](https://nanoodle.com/#library=clip-to-comic) | Sample six frames and retell the action as a four-panel comic. | Your clip | [Recipe](recipes/clip-to-comic.md) · [JSON](graphs/clip-to-comic.noodle-graph.json) |
| [Animate one action](https://nanoodle.com/#library=act-it-out) | Create a still, describe one movement and check which details moved in the clip. | Sample text | [Recipe](recipes/act-it-out.md) · [JSON](graphs/act-it-out.noodle-graph.json) |
| [Follow a hidden object](https://nanoodle.com/#library=permanence-check) | Animate an object passing behind an obstacle and check what emerges. | Sample text | [Recipe](recipes/permanence-check.md) · [JSON](graphs/permanence-check.noodle-graph.json) |
| [Retell a picture in words](https://nanoodle.com/#library=relay-drift) | Pass a scene between writers and painters using only descriptions. | Sample text | [Recipe](recipes/relay-drift.md) · [JSON](graphs/relay-drift.noodle-graph.json) |
| [Turn an idea into a 3D model](https://nanoodle.com/#library=idea-to-3d-model) | Describe an object, draw a reference and turn it into a downloadable 3D model. | Sample text | [Recipe](recipes/idea-to-3d-model.md) · [JSON](graphs/idea-to-3d-model.noodle-graph.json) |
| [Make a rigged character](https://nanoodle.com/#library=character-to-rigged) | Turn a character brief into a picture and a 3D model with a skeleton. | Sample text | [Recipe](recipes/character-to-rigged.md) · [JSON](graphs/character-to-rigged.noodle-graph.json) |
| [View a photo as 3D points](https://nanoodle.com/#library=photo-to-3d-splat) | Turn an object photo into a cloud of colored points you can orbit. | Your photo | [Recipe](recipes/photo-to-3d-splat.md) · [JSON](graphs/photo-to-3d-splat.noodle-graph.json) |
| [Make a textured 3D prop](https://nanoodle.com/#library=photo-to-game-ready-mesh) | Rebuild a single object from a photo and inspect the textured GLB. | Your photo | [Recipe](recipes/photo-to-game-ready-mesh.md) · [JSON](graphs/photo-to-game-ready-mesh.noodle-graph.json) |
| [Rebuild a scene from a photo](https://nanoodle.com/#library=photo-to-scene-mesh) | Estimate depth in a scene photo and turn the visible surfaces into a 3D mesh. | Your photo | [Recipe](recipes/photo-to-scene-mesh.md) · [JSON](graphs/photo-to-scene-mesh.noodle-graph.json) |
| [Simplify a 3D mesh](https://nanoodle.com/#library=mesh-diet) | Build a textured 3D model from a photo and reduce its face count. | Your photo | [Recipe](recipes/mesh-diet.md) · [JSON](graphs/mesh-diet.noodle-graph.json) |
| [Make a photo speak](https://nanoodle.com/#library=talking-photo) | Pair a portrait with a short script and generate a talking clip. | Your photo | [Recipe](recipes/talking-photo.md) · [JSON](graphs/talking-photo.noodle-graph.json) |
| [Repaint the clip, keep the action](https://nanoodle.com/#library=repaint-the-clip) | Upload a short clip. Restyle every frame in one new look, then check that the same subjects do the same action in the same order. | Your clip | [Recipe](recipes/repaint-the-clip.md) · [JSON](graphs/repaint-the-clip.noodle-graph.json) |

## Sound, speech and music

| Open in Nanoodle | What you’ll do | Start with | Files |
| --- | --- | --- | --- |
| [Score a scene two ways](https://nanoodle.com/#library=composer-watches-your-film) | Compare music written from sampled frames with music written from text alone. | Sample text | [Recipe](recipes/composer-watches-your-film.md) · [JSON](graphs/composer-watches-your-film.noodle-graph.json) |
| [Check a spoken announcement](https://nanoodle.com/#library=say-it-back) | Write an announcement, read it aloud and transcribe the recording. | Sample text | [Recipe](recipes/say-it-back.md) · [JSON](graphs/say-it-back.noodle-graph.json) |
| [Clean speech in a noisy clip](https://nanoodle.com/#library=clean-voice-rescue) | Make a noisy market scene and compare transcripts before and after isolating the voice. | Sample text | [Recipe](recipes/clean-voice-rescue.md) · [JSON](graphs/clean-voice-rescue.noodle-graph.json) |
| [Dub a clip into another language](https://nanoodle.com/#library=dub-the-clip) | Upload a clip with speech. Re-voice it in another language, then check every fact survived the round trip. | Your clip | [Recipe](recipes/dub-the-clip.md) · [JSON](graphs/dub-the-clip.noodle-graph.json) |
| [Foley a silent clip](https://nanoodle.com/#library=foley-the-clip) | Upload a silent clip. Card the sounds its picture calls for, generate the foley track, and check a blind listener hears every one. | Your clip | [Recipe](recipes/foley-the-clip.md) · [JSON](graphs/foley-the-clip.noodle-graph.json) |
| [Change a song’s style](https://nanoodle.com/#library=cover-version) | Write and sing an original song, make a cover and compare the words in both recordings. | Sample text | [Recipe](recipes/cover-version.md) · [JSON](graphs/cover-version.noodle-graph.json) |
| [Draw a scene from its sound](https://nanoodle.com/#library=hear-it-paint-it) | Make a soundscape, describe the events by ear and illustrate the description. | Sample text | [Recipe](recipes/hear-it-paint-it.md) · [JSON](graphs/hear-it-paint-it.noodle-graph.json) |
| [Turn a picture into music and back](https://nanoodle.com/#library=paint-through-music) | Score a scene, listen to the result and paint a second scene from the music. | Sample text | [Recipe](recipes/paint-through-music.md) · [JSON](graphs/paint-through-music.noodle-graph.json) |
| [Score a still image](https://nanoodle.com/#library=score-the-still) | Translate a picture into a music brief and compare the track with the intended mood. | Sample text | [Recipe](recipes/score-the-still.md) · [JSON](graphs/score-the-still.noodle-graph.json) |
| [Listen for a chord](https://nanoodle.com/#library=chord-check) | Generate a short performance and compare the notes a listener hears with the requested chord. | Sample text | [Recipe](recipes/chord-check.md) · [JSON](graphs/chord-check.noodle-graph.json) |
| [Listen for three echoes](https://nanoodle.com/#library=echo-check) | Make two recordings of a single strike followed by three echoes. Count the sounds and listen for the fade. | Sample text | [Recipe](recipes/echo-check.md) · [JSON](graphs/echo-check.noodle-graph.json) |
| [Compare voice and emotion](https://nanoodle.com/#library=feeling-check) | Make two recordings of an announcement. Does the second delivery sound closer to the intended emotion? | Sample text | [Recipe](recipes/feeling-check.md) · [JSON](graphs/feeling-check.noodle-graph.json) |
| [Check a spoken rhyme](https://nanoodle.com/#library=rhyme-check) | Write a four-line poem, perform it and compare the rhyme pattern with the plan. | Sample text | [Recipe](recipes/rhyme-check.md) · [JSON](graphs/rhyme-check.noodle-graph.json) |
| [Read a melody from a score](https://nanoodle.com/#library=sheet-music-check) | Draw a short melody and compare the notes and timing with the original bars. | Sample text | [Recipe](recipes/sheet-music-check.md) · [JSON](graphs/sheet-music-check.noodle-graph.json) |
| [Read my lips](https://nanoodle.com/#library=read-my-lips) | Design a five-word line where every word has a different mouth shape, have a statue speak it, then throw the sound away and let a blind reader transcribe the mouth alone from eight silent frames. | Sample text | [Recipe](recipes/read-my-lips.md) · [JSON](graphs/read-my-lips.noodle-graph.json) |

## Puzzles and games

| Open in Nanoodle | What you’ll do | Start with | Files |
| --- | --- | --- | --- |
| [Trace a maze](https://nanoodle.com/#library=maze-solve-audit) | Draw a maze from a plan and see whether the pictured path is walkable. | Sample text | [Recipe](recipes/maze-solve-audit.md) · [JSON](graphs/maze-solve-audit.noodle-graph.json) |
| [Check a 4×4 Sudoku](https://nanoodle.com/#library=sudoku-check) | Draw a small Sudoku and test the solution against its clues. | Sample text | [Recipe](recipes/sudoku-check.md) · [JSON](graphs/sudoku-check.noodle-graph.json) |
| [Solve a picture grid](https://nanoodle.com/#library=nonogram-check) | Turn row and column clues into a filled 5×5 grid and check each run of dark cells. | Sample text | [Recipe](recipes/nonogram-check.md) · [JSON](graphs/nonogram-check.noodle-graph.json) |
| [Place chess queens](https://nanoodle.com/#library=queens-check) | Make a chess puzzle and check whether any two queens attack each other. | Sample text | [Recipe](recipes/queens-check.md) · [JSON](graphs/queens-check.noodle-graph.json) |
| [Find a knight’s moves](https://nanoodle.com/#library=knight-check) | Draw a board showing the squares a chess knight can reach in one move. | Sample text | [Recipe](recipes/knight-check.md) · [JSON](graphs/knight-check.noodle-graph.json) |
| [Trace a double jump](https://nanoodle.com/#library=checkers-check) | Draw a checkers position and test each jump in the proposed path. | Sample text | [Recipe](recipes/checkers-check.md) · [JSON](graphs/checkers-check.noodle-graph.json) |
| [Count neighboring mines](https://nanoodle.com/#library=minesweeper-check) | Draw a small minefield and verify the clue numbers against the pictured mines. | Sample text | [Recipe](recipes/minesweeper-check.md) · [JSON](graphs/minesweeper-check.noodle-graph.json) |
| [Score a code-breaking guess](https://nanoodle.com/#library=mastermind-check) | Make a code and guess, then check the feedback for color and position. | Sample text | [Recipe](recipes/mastermind-check.md) · [JSON](graphs/mastermind-check.noodle-graph.json) |
| [Check a grid of changing lights](https://nanoodle.com/#library=lights-out-check) | Draw the starting lights, the button presses and the result. Check which lights flip more than once. | Sample text | [Recipe](recipes/lights-out-check.md) · [JSON](graphs/lights-out-check.noodle-graph.json) |
| [Connect matching dots](https://nanoodle.com/#library=flow-check) | Draw paths between paired endpoints and check the routes on the grid. | Sample text | [Recipe](recipes/flow-check.md) · [JSON](graphs/flow-check.noodle-graph.json) |
| [Check a domino chain](https://nanoodle.com/#library=domino-check) | Draw a set of dominoes and check the chain against the puzzle rules. | Sample text | [Recipe](recipes/domino-check.md) · [JSON](graphs/domino-check.noodle-graph.json) |
| [Color a map](https://nanoodle.com/#library=map-colouring-check) | Fill neighboring regions with colors and inspect every shared boundary. | Sample text | [Recipe](recipes/map-colouring-check.md) · [JSON](graphs/map-colouring-check.noodle-graph.json) |
| [Measure water with two jugs](https://nanoodle.com/#library=jug-check) | Draw a sequence of fills, pours and emptyings to reach a target volume. | Sample text | [Recipe](recipes/jug-check.md) · [JSON](graphs/jug-check.noodle-graph.json) |
| [Move a stack of disks](https://nanoodle.com/#library=hanoi-check) | Illustrate a Tower of Hanoi solution and check the disks after each move. | Sample text | [Recipe](recipes/hanoi-check.md) · [JSON](graphs/hanoi-check.noodle-graph.json) |
| [Plan a river crossing](https://nanoodle.com/#library=river-check) | Draw seven boat trips that get everyone across a river without leaving a forbidden pair alone. | Sample text | [Recipe](recipes/river-check.md) · [JSON](graphs/river-check.noodle-graph.json) |
| [Turn a cube and check the stickers](https://nanoodle.com/#library=twist-check) | Draw a cube after a few turns. Compare the 27 visible stickers with the expected pattern. | Sample text | [Recipe](recipes/twist-check.md) · [JSON](graphs/twist-check.noodle-graph.json) |
| [Advance a grid one turn](https://nanoodle.com/#library=life-check) | Picture one generation of Conway’s Game of Life and compare it with the starting cells. | Sample text | [Recipe](recipes/life-check.md) · [JSON](graphs/life-check.noodle-graph.json) |
| [Unfold a punched sheet](https://nanoodle.com/#library=punch-check) | Draw a folded paper puzzle and predict where the holes appear after unfolding. | Sample text | [Recipe](recipes/punch-check.md) · [JSON](graphs/punch-check.noodle-graph.json) |
| [Fold a paper cube](https://nanoodle.com/#library=cube-net-check) | Illustrate a flat cube pattern and compare the markings with the folded cube. | Sample text | [Recipe](recipes/cube-net-check.md) · [JSON](graphs/cube-net-check.noodle-graph.json) |
| [Fold a sheet twice and check the dots](https://nanoodle.com/#library=fold-check) | Predict which dots stay visible on a folded sheet. Compare your answer with two drawings. | Sample text | [Recipe](recipes/fold-check.md) · [JSON](graphs/fold-check.noodle-graph.json) |
| [Check a mosaic one tile at a time](https://nanoodle.com/#library=rewrite-check) | Turn a letter pattern into a row of tiles. A means a gold circle and B means a teal square. | Sample text | [Recipe](recipes/rewrite-check.md) · [JSON](graphs/rewrite-check.noodle-graph.json) |
| [Check each line in a binary search tree](https://nanoodle.com/#library=bst-check) | Draw a tree with seven numbers. Start each number at the top. Go left if it’s smaller than the number there and right if it’s larger. | Sample text | [Recipe](recipes/bst-check.md) · [JSON](graphs/bst-check.noodle-graph.json) |
| [Find the cheapest route on a map](https://nanoodle.com/#library=dijkstra-check) | Draw six stations. Each line has a price. Mark the cheapest route from A to F in red, then check whether the map shows all ten lines. | Sample text | [Recipe](recipes/dijkstra-check.md) · [JSON](graphs/dijkstra-check.noodle-graph.json) |

## Words, symbols and codes

| Open in Nanoodle | What you’ll do | Start with | Files |
| --- | --- | --- | --- |
| [Build a word square](https://nanoodle.com/#library=word-square-check) | Fill a four-letter grid and compare each row with the matching column. | Sample text | [Recipe](recipes/word-square-check.md) · [JSON](graphs/word-square-check.noodle-graph.json) |
| [Build a word ladder](https://nanoodle.com/#library=ladder-check) | Connect two words by changing one letter at each step, then check the printed ladder. | Sample text | [Recipe](recipes/ladder-check.md) · [JSON](graphs/ladder-check.noodle-graph.json) |
| [Spell with element symbols](https://nanoodle.com/#library=element-check) | Write a word using chemical symbols and check the letter groups. | Sample text | [Recipe](recipes/element-check.md) · [JSON](graphs/element-check.noodle-graph.json) |
| [Decode a symbol cipher](https://nanoodle.com/#library=pigpen-check) | Draw a Pigpen cipher message and compare the symbols with the key. | Sample text | [Recipe](recipes/pigpen-check.md) · [JSON](graphs/pigpen-check.noodle-graph.json) |
| [Write Roman numerals](https://nanoodle.com/#library=roman-check) | Turn a number into a Roman inscription and check its value and spelling. | Sample text | [Recipe](recipes/roman-check.md) · [JSON](graphs/roman-check.noodle-graph.json) |
| [Read dots and dashes](https://nanoodle.com/#library=morse-check) | Draw a Morse message and decode the lengths and gaps. | Sample text | [Recipe](recipes/morse-check.md) · [JSON](graphs/morse-check.noodle-graph.json) |
| [Decode a seven-bit message](https://nanoodle.com/#library=hamming-check) | Draw a Hamming code and check the data and parity bits. | Sample text | [Recipe](recipes/hamming-check.md) · [JSON](graphs/hamming-check.noodle-graph.json) |
| [Verify a check digit](https://nanoodle.com/#library=luhn-check) | Picture a numeric code and check its final digit with the Luhn calculation. | Sample text | [Recipe](recipes/luhn-check.md) · [JSON](graphs/luhn-check.noodle-graph.json) |
| [Read a raised-dot word](https://nanoodle.com/#library=braille-check) | Picture a word in Braille and compare its dot patterns with the requested letters. | Sample text | [Recipe](recipes/braille-check.md) · [JSON](graphs/braille-check.noodle-graph.json) |
| [Read a handshape](https://nanoodle.com/#library=fingerspell-check) | Spell a word with handshapes and compare each pose with the requested letter. | Sample text | [Recipe](recipes/fingerspell-check.md) · [JSON](graphs/fingerspell-check.noodle-graph.json) |
| [Read flag positions](https://nanoodle.com/#library=semaphore-check) | Illustrate a semaphore message and check each pair of flag angles. | Sample text | [Recipe](recipes/semaphore-check.md) · [JSON](graphs/semaphore-check.noodle-graph.json) |
| [Test a public sign](https://nanoodle.com/#library=pictogram-check) | Design five signs for a venue and see what a reader thinks each one means. | Sample text | [Recipe](recipes/pictogram-check.md) · [JSON](graphs/pictogram-check.noodle-graph.json) |
| [Draw a coat of arms](https://nanoodle.com/#library=blazon-check) | Paint a shield from a written description and compare the symbols and colors. | Sample text | [Recipe](recipes/blazon-check.md) · [JSON](graphs/blazon-check.noodle-graph.json) |
| [Sort a library shelf](https://nanoodle.com/#library=dewey-check) | Illustrate a row of books and check the order of the spine labels. | Sample text | [Recipe](recipes/dewey-check.md) · [JSON](graphs/dewey-check.noodle-graph.json) |
| [Check a DNA tile diagram](https://nanoodle.com/#library=dna-check) | Draw two rows of letter tiles and compare the pairs with the diagram brief. | Sample text | [Recipe](recipes/dna-check.md) · [JSON](graphs/dna-check.noodle-graph.json) |
| [Inspect a fingerprint drawing](https://nanoodle.com/#library=fingerprint-check) | Illustrate a fingerprint pattern and compare its ridges with the requested features. | Sample text | [Recipe](recipes/fingerprint-check.md) · [JSON](graphs/fingerprint-check.noodle-graph.json) |
| [Can a scanner read the label?](https://nanoodle.com/#library=barcode-check) | Draw a product label and compare the printed digits with the barcode. | Sample text | [Recipe](recipes/barcode-check.md) · [JSON](graphs/barcode-check.noodle-graph.json) |

## Numbers, time and notation

| Open in Nanoodle | What you’ll do | Start with | Files |
| --- | --- | --- | --- |
| [Add on an abacus](https://nanoodle.com/#library=abacus-check) | Draw a sum on a Japanese abacus and check the beads against the arithmetic. | Sample text | [Recipe](recipes/abacus-check.md) · [JSON](graphs/abacus-check.noodle-graph.json) |
| [Solve a letter sum](https://nanoodle.com/#library=alphametic-check) | Illustrate a puzzle where letters stand for digits and check the proposed solution. | Sample text | [Recipe](recipes/alphametic-check.md) · [JSON](graphs/alphametic-check.noodle-graph.json) |
| [Trace a sorting network](https://nanoodle.com/#library=sort-check) | Draw a sequence of pairwise comparisons that sorts four digits. | Sample text | [Recipe](recipes/sort-check.md) · [JSON](graphs/sort-check.noodle-graph.json) |
| [Sort objects into sets](https://nanoodle.com/#library=venn-check) | Make a Venn diagram and check which region contains each object. | Sample text | [Recipe](recipes/venn-check.md) · [JSON](graphs/venn-check.noodle-graph.json) |
| [Lay out a month](https://nanoodle.com/#library=calendar-check) | Draw a calendar from a starting weekday and month length and check each date. | Sample text | [Recipe](recipes/calendar-check.md) · [JSON](graphs/calendar-check.noodle-graph.json) |
| [Read a clock face](https://nanoodle.com/#library=clock-check) | Draw an analog clock for a requested time and read the hands back. | Sample text | [Recipe](recipes/clock-check.md) · [JSON](graphs/clock-check.noodle-graph.json) |
| [Read a digital clock](https://nanoodle.com/#library=segment-check) | Draw a segmented display and check which bars form each digit. | Sample text | [Recipe](recipes/segment-check.md) · [JSON](graphs/segment-check.noodle-graph.json) |
| [Check a guitar chord chart](https://nanoodle.com/#library=fret-check) | Draw a fingering diagram and work out the pitches from the strings and frets. | Sample text | [Recipe](recipes/fret-check.md) · [JSON](graphs/fret-check.noodle-graph.json) |

## Pictures that play tricks

| Open in Nanoodle | What you’ll do | Start with | Files |
| --- | --- | --- | --- |
| [Stretch a hidden word](https://nanoodle.com/#library=anamorphosis-check) | Paint a word so wide it becomes readable only after squeezing the image. | Sample text | [Recipe](recipes/anamorphosis-check.md) · [JSON](graphs/anamorphosis-check.noodle-graph.json) |
| [Flip a wireframe cube](https://nanoodle.com/#library=bistable-check) | Draw a Necker cube and test whether the same lines suggest two orientations. | Sample text | [Recipe](recipes/bistable-check.md) · [JSON](graphs/bistable-check.noodle-graph.json) |
| [Camouflage an animal](https://nanoodle.com/#library=blend-check) | Hide an animal in a habitat and see whether a fresh viewer can find it. | Sample text | [Recipe](recipes/blend-check.md) · [JSON](graphs/blend-check.noodle-graph.json) |
| [Draw an impossible triangle](https://nanoodle.com/#library=impossible-loop-check) | Build a Penrose triangle and check where the depth order reverses. | Sample text | [Recipe](recipes/impossible-loop-check.md) · [JSON](graphs/impossible-loop-check.noodle-graph.json) |
| [Hide a number in color](https://nanoodle.com/#library=ishihara-check) | Design a dotted plate and test how much the number depends on color. | Sample text | [Recipe](recipes/ishihara-check.md) · [JSON](graphs/ishihara-check.noodle-graph.json) |
| [Suggest a shape with gaps](https://nanoodle.com/#library=kanizsa-check) | Arrange cutout disks so an unwritten shape appears between them. | Sample text | [Recipe](recipes/kanizsa-check.md) · [JSON](graphs/kanizsa-check.noodle-graph.json) |
| [Make a shape from empty space](https://nanoodle.com/#library=negative-space-check) | Arrange silhouettes so that the gap between them forms a shape in the sky. | Sample text | [Recipe](recipes/negative-space-check.md) · [JSON](graphs/negative-space-check.noodle-graph.json) |
| [Reveal a second word](https://nanoodle.com/#library=red-reveal-check) | Layer two words in different colors and see what a simulated red filter reveals. | Sample text | [Recipe](recipes/red-reveal-check.md) · [JSON](graphs/red-reveal-check.noodle-graph.json) |
| [Read a picture at two sizes](https://nanoodle.com/#library=squint-test) | Arrange small objects to form a larger shape that stays clear in a tiny preview. | Sample text | [Recipe](recipes/squint-test.md) · [JSON](graphs/squint-test.noodle-graph.json) |
| [Compare a stereo pair](https://nanoodle.com/#library=stereo-check) | Draw the same tabletop scene from two slightly different viewpoints. | Sample text | [Recipe](recipes/stereo-check.md) · [JSON](graphs/stereo-check.noodle-graph.json) |
| [Separate words from ink colors](https://nanoodle.com/#library=stroop-check) | Print color names in conflicting inks and ask readers to report each independently. | Sample text | [Recipe](recipes/stroop-check.md) · [JSON](graphs/stroop-check.noodle-graph.json) |
| [Check the picture inside the frame](https://nanoodle.com/#library=droste-check) | Hang a painting in a plain room. Check that its five objects stay inside the frame and appear in the requested order. | Sample text | [Recipe](recipes/droste-check.md) · [JSON](graphs/droste-check.noodle-graph.json) |

## Composition and illustration

| Open in Nanoodle | What you’ll do | Start with | Files |
| --- | --- | --- | --- |
| [Show the inside of an object](https://nanoodle.com/#library=cutaway-check) | Draw a cutaway and compare the visible parts with the requested interior. | Sample text | [Recipe](recipes/cutaway-check.md) · [JSON](graphs/cutaway-check.noodle-graph.json) |
| [Take an object apart](https://nanoodle.com/#library=exploded-check) | Illustrate separated parts and compare how they would fit back together. | Sample text | [Recipe](recipes/exploded-check.md) · [JSON](graphs/exploded-check.noodle-graph.json) |
| [Compare front and back views](https://nanoodle.com/#library=turnaround-check) | Show the same display from opposite sides and check which details should reverse. | Sample text | [Recipe](recipes/turnaround-check.md) · [JSON](graphs/turnaround-check.noodle-graph.json) |
| [Show a change over time](https://nanoodle.com/#library=metamorphosis-check) | Paint a before-and-after pair for a transformation in one setting. | Sample text | [Recipe](recipes/metamorphosis-check.md) · [JSON](graphs/metamorphosis-check.noodle-graph.json) |
| [Remove an object and its traces](https://nanoodle.com/#library=vanish-check) | Erase one object from a scene and look for signs that it was there. | Sample text | [Recipe](recipes/vanish-check.md) · [JSON](graphs/vanish-check.noodle-graph.json) |
| [Place the focus in a scene](https://nanoodle.com/#library=focus-check) | Arrange objects at different distances and put one depth in sharp focus. | Sample text | [Recipe](recipes/focus-check.md) · [JSON](graphs/focus-check.noodle-graph.json) |
| [Compare object sizes](https://nanoodle.com/#library=scale-check) | Place familiar objects together and check their relative heights. | Sample text | [Recipe](recipes/scale-check.md) · [JSON](graphs/scale-check.noodle-graph.json) |
| [Balance a stack of objects](https://nanoodle.com/#library=stack-check) | Draw a tower and compare the shape and order of its supports. | Sample text | [Recipe](recipes/stack-check.md) · [JSON](graphs/stack-check.noodle-graph.json) |
| [Test a vanishing point](https://nanoodle.com/#library=perspective-check) | Draw a one-point perspective scene and check the direction of its receding edges. | Sample text | [Recipe](recipes/perspective-check.md) · [JSON](graphs/perspective-check.noodle-graph.json) |
| [Match a reflection](https://nanoodle.com/#library=mirror-check) | Paint a lakeshore and compare the landmarks with their reflections. | Sample text | [Recipe](recipes/mirror-check.md) · [JSON](graphs/mirror-check.noodle-graph.json) |
| [Check the direction of shadows](https://nanoodle.com/#library=shadow-check) | Place objects under one sun and compare their cast shadows. | Sample text | [Recipe](recipes/shadow-check.md) · [JSON](graphs/shadow-check.noodle-graph.json) |
| [Make a shadow picture](https://nanoodle.com/#library=shadow-play-check) | Arrange objects so their combined shadow takes a recognizable shape. | Sample text | [Recipe](recipes/shadow-play-check.md) · [JSON](graphs/shadow-play-check.noodle-graph.json) |
| [Compare water and rock detail](https://nanoodle.com/#library=shutter-check) | Draw a waterfall scene with a chosen exposure and inspect how motion looks. | Sample text | [Recipe](recipes/shutter-check.md) · [JSON](graphs/shutter-check.noodle-graph.json) |
| [Freeze a moving ball](https://nanoodle.com/#library=strobe-check) | Show successive positions of a ball at equal time intervals in one picture. | Sample text | [Recipe](recipes/strobe-check.md) · [JSON](graphs/strobe-check.noodle-graph.json) |

## Patterns and materials

| Open in Nanoodle | What you’ll do | Start with | Files |
| --- | --- | --- | --- |
| [Test a repeating tile](https://nanoodle.com/#library=tile-check) | Create a repeating pattern and look for visible seams along the edges. | Sample text | [Recipe](recipes/tile-check.md) · [JSON](graphs/tile-check.noodle-graph.json) |
| [Trace a woven pattern](https://nanoodle.com/#library=weave-check) | Draw a close-up of plain weave and check where threads cross. | Sample text | [Recipe](recipes/weave-check.md) · [JSON](graphs/weave-check.noodle-graph.json) |
| [Reflect a pattern across a square](https://nanoodle.com/#library=kaleidoscope-check) | Draw a square design in four parts. Check the directions of small shapes as you cross the center lines. | Sample text | [Recipe](recipes/kaleidoscope-check.md) · [JSON](graphs/kaleidoscope-check.noodle-graph.json) |
| [Check a paint chart](https://nanoodle.com/#library=paint-mix-check) | Illustrate a mixing chart and compare the painted results with the specified color rules. | Sample text | [Recipe](recipes/paint-mix-check.md) · [JSON](graphs/paint-mix-check.noodle-graph.json) |
| [Show fluorescent colors](https://nanoodle.com/#library=glow-check) | Illustrate different materials under ultraviolet light and check the colors they emit. | Sample text | [Recipe](recipes/glow-check.md) · [JSON](graphs/glow-check.noodle-graph.json) |
| [Draw a heat map](https://nanoodle.com/#library=thermal-check) | Draw a thermal image and compare the color of each object with its planned temperature range. | Sample text | [Recipe](recipes/thermal-check.md) · [JSON](graphs/thermal-check.noodle-graph.json) |
| [Layer liquids by density](https://nanoodle.com/#library=settle-check) | Draw five layers in a clear cylinder and compare their order with the density list. | Sample text | [Recipe](recipes/settle-check.md) · [JSON](graphs/settle-check.noodle-graph.json) |
| [Compare piles of material](https://nanoodle.com/#library=repose-check) | Illustrate piles of loose material and compare the steepness of their sides. | Sample text | [Recipe](recipes/repose-check.md) · [JSON](graphs/repose-check.noodle-graph.json) |
| [Read a tree’s rings](https://nanoodle.com/#library=tree-ring-check) | Illustrate a cross-section and compare its ring widths with a sequence of growing seasons. | Sample text | [Recipe](recipes/tree-ring-check.md) · [JSON](graphs/tree-ring-check.noodle-graph.json) |
| [Count spirals in a flower](https://nanoodle.com/#library=phyllotaxis-check) | Illustrate a sunflower head and inspect the opposing families of seed spirals. | Sample text | [Recipe](recipes/phyllotaxis-check.md) · [JSON](graphs/phyllotaxis-check.noodle-graph.json) |
| [Trace a drawn knot](https://nanoodle.com/#library=knot-check) | Draw a closed strand and compare the crossings with a knot diagram. | Sample text | [Recipe](recipes/knot-check.md) · [JSON](graphs/knot-check.noodle-graph.json) |

## Science and diagrams

| Open in Nanoodle | What you’ll do | Start with | Files |
| --- | --- | --- | --- |
| [Balance a beam](https://nanoodle.com/#library=balance-check) | Illustrate a beam with weights and check which end should dip. | Sample text | [Recipe](recipes/balance-check.md) · [JSON](graphs/balance-check.noodle-graph.json) |
| [Follow a Newton’s cradle](https://nanoodle.com/#library=cradle-check) | Picture a row of swinging balls and check the motion at the opposite end. | Sample text | [Recipe](recipes/cradle-check.md) · [JSON](graphs/cradle-check.noodle-graph.json) |
| [Follow a gear train](https://nanoodle.com/#library=gear-check) | Draw two states of a set of gears and inspect how far each has turned. | Sample text | [Recipe](recipes/gear-check.md) · [JSON](graphs/gear-check.noodle-graph.json) |
| [Trace a pulley system](https://nanoodle.com/#library=pulley-check) | Illustrate a hoist and compare the movement of the rope and the load. | Sample text | [Recipe](recipes/pulley-check.md) · [JSON](graphs/pulley-check.noodle-graph.json) |
| [Compare stretched springs](https://nanoodle.com/#library=spring-check) | Draw a row of loaded springs and compare their extensions with the plan. | Sample text | [Recipe](recipes/spring-check.md) · [JSON](graphs/spring-check.noodle-graph.json) |
| [Trace a ball in flight](https://nanoodle.com/#library=trajectory-check) | Illustrate a ball crossing a field and compare the arc with its starting direction. | Sample text | [Recipe](recipes/trajectory-check.md) · [JSON](graphs/trajectory-check.noodle-graph.json) |
| [Trace a rolling wheel](https://nanoodle.com/#library=cycloid-check) | Picture the path of a point on a wheel as it rolls along a line. | Sample text | [Recipe](recipes/cycloid-check.md) · [JSON](graphs/cycloid-check.noodle-graph.json) |
| [Compare floating objects](https://nanoodle.com/#library=float-check) | Illustrate objects in a tank and check how much of each sits below the water. | Sample text | [Recipe](recipes/float-check.md) · [JSON](graphs/float-check.noodle-graph.json) |
| [Compare connected water levels](https://nanoodle.com/#library=level-check) | Illustrate oddly shaped vessels joined at the bottom and check their water surfaces. | Sample text | [Recipe](recipes/level-check.md) · [JSON](graphs/level-check.noodle-graph.json) |
| [Compare liquid in narrow tubes](https://nanoodle.com/#library=capillary-check) | Show liquid rising in tubes and compare the heights with the requested pattern. | Sample text | [Recipe](recipes/capillary-check.md) · [JSON](graphs/capillary-check.noodle-graph.json) |
| [Track a spreading spot](https://nanoodle.com/#library=diffusion-check) | Draw a dye stain at several times and compare its size in each view. | Sample text | [Recipe](recipes/diffusion-check.md) · [JSON](graphs/diffusion-check.noodle-graph.json) |
| [Draw a vibrating plate pattern](https://nanoodle.com/#library=chladni-check) | Picture sand on a vibrating plate and compare the lines with the selected pattern. | Sample text | [Recipe](recipes/chladni-check.md) · [JSON](graphs/chladni-check.noodle-graph.json) |
| [Trace an oscilloscope curve](https://nanoodle.com/#library=lissajous-check) | Draw a Lissajous figure and compare its loops with the signal settings. | Sample text | [Recipe](recipes/lissajous-check.md) · [JSON](graphs/lissajous-check.noodle-graph.json) |
| [Add two waveforms](https://nanoodle.com/#library=superposition-check) | Illustrate two waves and check whether a third line shows their sum. | Sample text | [Recipe](recipes/superposition-check.md) · [JSON](graphs/superposition-check.noodle-graph.json) |
| [Trace a circuit diagram](https://nanoodle.com/#library=circuit-check) | Draw a board of lamps and switches and check which lamps are lit. | Sample text | [Recipe](recipes/circuit-check.md) · [JSON](graphs/circuit-check.noodle-graph.json) |
| [Read color bands](https://nanoodle.com/#library=resistor-check) | Picture a row of resistors and decode the colored bands in the illustration. | Sample text | [Recipe](recipes/resistor-check.md) · [JSON](graphs/resistor-check.noodle-graph.json) |
| [Compare compass directions](https://nanoodle.com/#library=field-check) | Draw compasses around magnets and check which way the needles point. | Sample text | [Recipe](recipes/field-check.md) · [JSON](graphs/field-check.noodle-graph.json) |
| [Compare light at a distance](https://nanoodle.com/#library=falloff-check) | Illuminate a row of cards and check how brightness changes with distance. | Sample text | [Recipe](recipes/falloff-check.md) · [JSON](graphs/falloff-check.noodle-graph.json) |
| [Draw light bending in glass](https://nanoodle.com/#library=refraction-check) | See how a patterned wall looks through transparent objects and check the shift. | Sample text | [Recipe](recipes/refraction-check.md) · [JSON](graphs/refraction-check.noodle-graph.json) |
| [Check a lens diagram](https://nanoodle.com/#library=lens-check) | Illustrate a scene on an optics bench and compare the image with the lens setup. | Sample text | [Recipe](recipes/lens-check.md) · [JSON](graphs/lens-check.noodle-graph.json) |
| [Split light with a prism](https://nanoodle.com/#library=spectrum-check) | Draw a beam passing through a prism and compare the emerging colors. | Sample text | [Recipe](recipes/spectrum-check.md) · [JSON](graphs/spectrum-check.noodle-graph.json) |
| [Inspect a ball-and-stick model](https://nanoodle.com/#library=molecule-check) | Draw a molecular illustration and compare its atoms and bonds with the supplied key. | Sample text | [Recipe](recipes/molecule-check.md) · [JSON](graphs/molecule-check.noodle-graph.json) |
| [Read a contour map](https://nanoodle.com/#library=contour-check) | Draw a hill as contour lines and compare the steep and gentle slopes. | Sample text | [Recipe](recipes/contour-check.md) · [JSON](graphs/contour-check.noodle-graph.json) |
| [Map a constellation](https://nanoodle.com/#library=constellation-check) | Draw a star chart and compare the stars and connections with the requested figure. | Sample text | [Recipe](recipes/constellation-check.md) · [JSON](graphs/constellation-check.noodle-graph.json) |
| [Light a crescent moon](https://nanoodle.com/#library=moon-phase-check) | Draw a night scene and check the moon’s illuminated side against the light direction. | Sample text | [Recipe](recipes/moon-phase-check.md) · [JSON](graphs/moon-phase-check.noodle-graph.json) |
| [Compare seasons in orbit](https://nanoodle.com/#library=solstice-check) | Illustrate a planet at different points in its orbit and compare its tilted axis. | Sample text | [Recipe](recipes/solstice-check.md) · [JSON](graphs/solstice-check.noodle-graph.json) |

## Using a saved copy

Select **JSON** and download the raw file. Use **Load** in the editor to open it in the current workspace. Save your work first or switch to a blank workspace. For a self-contained link to this revision, use the portable link in its recipe. For scripts, use the JSON file with [JavaScript](https://github.com/nanoodlecom/nanoodle-js) or [Python](https://github.com/nanoodlecom/nanoodle-py).

[Example guides](https://nanoodle.com/guide/examples/) · [Field notes](https://nanoodle.com/guide/field-notes/) · [Evidence and limitations](evidence/README.md) · [Offline checks](CONTRIBUTING.md#offline-checks)
