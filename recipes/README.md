# Run headless

One recipe per catalog graph. Each file has offline `inspect` and paid `run` one-liners for the JavaScript and Python packages, using a share link regenerated from the committed graph.

Do not hand-edit these files — run `node scripts/make-recipes.mjs` after changing a graph. `npm test` checks each recipe's share link against `graphs/`.

`inspect` never calls the API. `run` needs `NANOGPT_API_KEY` and spends NanoGPT balance. Guide: [Run workflows headlessly](https://nanoodle.com/guide/run-headless).


| Recipe | Graph | Inputs |
| --- | --- | --- |
| [Abacus check, carry-audited](abacus-check.md) | [`graphs/abacus-check.noodle-graph.json`](../graphs/abacus-check.noodle-graph.json) | defaults in graph |
| [Act it out, motion-checked](act-it-out.md) | [`graphs/act-it-out.noodle-graph.json`](../graphs/act-it-out.noodle-graph.json) | defaults in graph |
| [ADetailer finisher](adetailer-finisher.md) | [`graphs/adetailer-finisher.noodle-graph.json`](../graphs/adetailer-finisher.noodle-graph.json) | needs Portrait |
| [Alphametic check, digit-assignment-audited](alphametic-check.md) | [`graphs/alphametic-check.noodle-graph.json`](../graphs/alphametic-check.noodle-graph.json) | defaults in graph |
| [Anamorphosis check, squeeze-audited](anamorphosis-check.md) | [`graphs/anamorphosis-check.noodle-graph.json`](../graphs/anamorphosis-check.noodle-graph.json) | defaults in graph |
| [Balance check, torque-audited](balance-check.md) | [`graphs/balance-check.noodle-graph.json`](../graphs/balance-check.noodle-graph.json) | defaults in graph |
| [Bar chart, number-checked](bar-chart-audit.md) | [`graphs/bar-chart-audit.noodle-graph.json`](../graphs/bar-chart-audit.noodle-graph.json) | defaults in graph |
| [Barcode check, width-decoded-audited](barcode-check.md) | [`graphs/barcode-check.noodle-graph.json`](../graphs/barcode-check.noodle-graph.json) | defaults in graph |
| [Bistable check, ambiguity-audited](bistable-check.md) | [`graphs/bistable-check.noodle-graph.json`](../graphs/bistable-check.noodle-graph.json) | defaults in graph |
| [Blazon check, counterchange-audited](blazon-check.md) | [`graphs/blazon-check.noodle-graph.json`](../graphs/blazon-check.noodle-graph.json) | defaults in graph |
| [Blend check, camouflage-audited](blend-check.md) | [`graphs/blend-check.noodle-graph.json`](../graphs/blend-check.noodle-graph.json) | defaults in graph |
| [Bookshelf next-read, phantom-checked](bookshelf-next-read.md) | [`graphs/bookshelf-next-read.noodle-graph.json`](../graphs/bookshelf-next-read.noodle-graph.json) | needs Shelf photo |
| [Braille check, dot-audited](braille-check.md) | [`graphs/braille-check.noodle-graph.json`](../graphs/braille-check.noodle-graph.json) | defaults in graph |
| [Calendar check, weekday-audited](calendar-check.md) | [`graphs/calendar-check.noodle-graph.json`](../graphs/calendar-check.noodle-graph.json) | defaults in graph |
| [Capillary check, rise-audited](capillary-check.md) | [`graphs/capillary-check.noodle-graph.json`](../graphs/capillary-check.noodle-graph.json) | defaults in graph |
| [Character to rigged, skin-verified](character-to-rigged.md) | [`graphs/character-to-rigged.noodle-graph.json`](../graphs/character-to-rigged.noodle-graph.json) | defaults in graph |
| [Checkers check, jump-audited](checkers-check.md) | [`graphs/checkers-check.noodle-graph.json`](../graphs/checkers-check.noodle-graph.json) | defaults in graph |
| [Chladni check, mode-audited](chladni-check.md) | [`graphs/chladni-check.noodle-graph.json`](../graphs/chladni-check.noodle-graph.json) | defaults in graph |
| [Chord check, pitch-audited](chord-check.md) | [`graphs/chord-check.noodle-graph.json`](../graphs/chord-check.noodle-graph.json) | defaults in graph |
| [Circuit check, wiring-audited](circuit-check.md) | [`graphs/circuit-check.noodle-graph.json`](../graphs/circuit-check.noodle-graph.json) | defaults in graph |
| [Clean-voice rescue, transcript-scored](clean-voice-rescue.md) | [`graphs/clean-voice-rescue.noodle-graph.json`](../graphs/clean-voice-rescue.noodle-graph.json) | defaults in graph |
| [Clip to comic, order-checked](clip-to-comic.md) | [`graphs/clip-to-comic.noodle-graph.json`](../graphs/clip-to-comic.noodle-graph.json) | needs Clip |
| [Clock check, time-audited](clock-check.md) | [`graphs/clock-check.noodle-graph.json`](../graphs/clock-check.noodle-graph.json) | defaults in graph |
| [A composer that watches your film](composer-watches-your-film.md) | [`graphs/composer-watches-your-film.noodle-graph.json`](../graphs/composer-watches-your-film.noodle-graph.json) | defaults in graph |
| [Constellation check, asterism-audited](constellation-check.md) | [`graphs/constellation-check.noodle-graph.json`](../graphs/constellation-check.noodle-graph.json) | defaults in graph |
| [Contour check, gradient-audited](contour-check.md) | [`graphs/contour-check.noodle-graph.json`](../graphs/contour-check.noodle-graph.json) | defaults in graph |
| [Cover version, lyric-checked](cover-version.md) | [`graphs/cover-version.noodle-graph.json`](../graphs/cover-version.noodle-graph.json) | defaults in graph |
| [Cradle check, transfer-audited](cradle-check.md) | [`graphs/cradle-check.noodle-graph.json`](../graphs/cradle-check.noodle-graph.json) | defaults in graph |
| [Cube net check, fold-audited](cube-net-check.md) | [`graphs/cube-net-check.noodle-graph.json`](../graphs/cube-net-check.noodle-graph.json) | defaults in graph |
| [Cutaway check, interior-audited](cutaway-check.md) | [`graphs/cutaway-check.noodle-graph.json`](../graphs/cutaway-check.noodle-graph.json) | defaults in graph |
| [Cycloid check, rolling-audited](cycloid-check.md) | [`graphs/cycloid-check.noodle-graph.json`](../graphs/cycloid-check.noodle-graph.json) | defaults in graph |
| [Dewey check, decimal-audited](dewey-check.md) | [`graphs/dewey-check.noodle-graph.json`](../graphs/dewey-check.noodle-graph.json) | defaults in graph |
| [Diffusion check, square-root-audited](diffusion-check.md) | [`graphs/diffusion-check.noodle-graph.json`](../graphs/diffusion-check.noodle-graph.json) | defaults in graph |
| [DNA check, reverse-complement-audited](dna-check.md) | [`graphs/dna-check.noodle-graph.json`](../graphs/dna-check.noodle-graph.json) | defaults in graph |
| [Domino check, matching-chain-audited](domino-check.md) | [`graphs/domino-check.noodle-graph.json`](../graphs/domino-check.noodle-graph.json) | defaults in graph |
| [Droste check, recursion-audited](droste-check.md) | [`graphs/droste-check.noodle-graph.json`](../graphs/droste-check.noodle-graph.json) | defaults in graph |
| [Echo check, reflection-audited](echo-check.md) | [`graphs/echo-check.noodle-graph.json`](../graphs/echo-check.noodle-graph.json) | defaults in graph |
| [Edit with references](edit-with-references.md) | [`graphs/edit-with-references.noodle-graph.json`](../graphs/edit-with-references.noodle-graph.json) | needs Main photo, Reference 1 · outfit, Reference 2 · accessory, Reference 3 · companion |
| [Element check, symbol-audited](element-check.md) | [`graphs/element-check.noodle-graph.json`](../graphs/element-check.noodle-graph.json) | defaults in graph |
| [Exploded check, disassembly-audited](exploded-check.md) | [`graphs/exploded-check.noodle-graph.json`](../graphs/exploded-check.noodle-graph.json) | defaults in graph |
| [Falloff check, inverse-square-audited](falloff-check.md) | [`graphs/falloff-check.noodle-graph.json`](../graphs/falloff-check.noodle-graph.json) | defaults in graph |
| [Feeling check, emotion-audited](feeling-check.md) | [`graphs/feeling-check.noodle-graph.json`](../graphs/feeling-check.noodle-graph.json) | defaults in graph |
| [Field check, field-audited](field-check.md) | [`graphs/field-check.noodle-graph.json`](../graphs/field-check.noodle-graph.json) | defaults in graph |
| [Fingerprint check, topology-audited](fingerprint-check.md) | [`graphs/fingerprint-check.noodle-graph.json`](../graphs/fingerprint-check.noodle-graph.json) | defaults in graph |
| [Fingerspell check, handshape-audited](fingerspell-check.md) | [`graphs/fingerspell-check.noodle-graph.json`](../graphs/fingerspell-check.noodle-graph.json) | defaults in graph |
| [Float check, buoyancy-audited](float-check.md) | [`graphs/float-check.noodle-graph.json`](../graphs/float-check.noodle-graph.json) | defaults in graph |
| [Flow check, path-law-audited](flow-check.md) | [`graphs/flow-check.noodle-graph.json`](../graphs/flow-check.noodle-graph.json) | defaults in graph |
| [Focus check, depth-of-field-audited](focus-check.md) | [`graphs/focus-check.noodle-graph.json`](../graphs/focus-check.noodle-graph.json) | defaults in graph |
| [Fret check, tuning-audited](fret-check.md) | [`graphs/fret-check.noodle-graph.json`](../graphs/fret-check.noodle-graph.json) | defaults in graph |
| [Fridge to feast](fridge-to-feast.md) | [`graphs/fridge-to-feast.noodle-graph.json`](../graphs/fridge-to-feast.noodle-graph.json) | needs Fridge photo |
| [Gear check, transmission-audited](gear-check.md) | [`graphs/gear-check.noodle-graph.json`](../graphs/gear-check.noodle-graph.json) | defaults in graph |
| [Glow check, fluorescence-audited](glow-check.md) | [`graphs/glow-check.noodle-graph.json`](../graphs/glow-check.noodle-graph.json) | defaults in graph |
| [Haircut preview, identity-checked](haircut-preview.md) | [`graphs/haircut-preview.noodle-graph.json`](../graphs/haircut-preview.noodle-graph.json) | needs Portrait photo |
| [Hamming check, syndrome-audited](hamming-check.md) | [`graphs/hamming-check.noodle-graph.json`](../graphs/hamming-check.noodle-graph.json) | defaults in graph |
| [Hanoi check, tower-audited](hanoi-check.md) | [`graphs/hanoi-check.noodle-graph.json`](../graphs/hanoi-check.noodle-graph.json) | defaults in graph |
| [Hear it, paint it](hear-it-paint-it.md) | [`graphs/hear-it-paint-it.noodle-graph.json`](../graphs/hear-it-paint-it.noodle-graph.json) | defaults in graph |
| [Hidden word, object-coded](hidden-word.md) | [`graphs/hidden-word.noodle-graph.json`](../graphs/hidden-word.noodle-graph.json) | defaults in graph |
| [Humanize a comment](humanize-comment.md) | [`graphs/humanize-comment.noodle-graph.json`](../graphs/humanize-comment.noodle-graph.json) | defaults in graph |
| [Idea to 3D model](idea-to-3d-model.md) | [`graphs/idea-to-3d-model.noodle-graph.json`](../graphs/idea-to-3d-model.noodle-graph.json) | defaults in graph |
| [Impossible loop check, cycle-audited](impossible-loop-check.md) | [`graphs/impossible-loop-check.noodle-graph.json`](../graphs/impossible-loop-check.noodle-graph.json) | defaults in graph |
| [Ishihara check, hue-only-audited](ishihara-check.md) | [`graphs/ishihara-check.noodle-graph.json`](../graphs/ishihara-check.noodle-graph.json) | defaults in graph |
| [Jug check, pour-audited](jug-check.md) | [`graphs/jug-check.noodle-graph.json`](../graphs/jug-check.noodle-graph.json) | defaults in graph |
| [Kaleidoscope check, symmetry-audited](kaleidoscope-check.md) | [`graphs/kaleidoscope-check.noodle-graph.json`](../graphs/kaleidoscope-check.noodle-graph.json) | defaults in graph |
| [Kanizsa check, illusion-audited](kanizsa-check.md) | [`graphs/kanizsa-check.noodle-graph.json`](../graphs/kanizsa-check.noodle-graph.json) | defaults in graph |
| [Knight check, reach-audited](knight-check.md) | [`graphs/knight-check.noodle-graph.json`](../graphs/knight-check.noodle-graph.json) | defaults in graph |
| [Knot check, crossing-audited](knot-check.md) | [`graphs/knot-check.noodle-graph.json`](../graphs/knot-check.noodle-graph.json) | defaults in graph |
| [Ladder check, word-ladder-audited](ladder-check.md) | [`graphs/ladder-check.noodle-graph.json`](../graphs/ladder-check.noodle-graph.json) | defaults in graph |
| [Lens check, projection-audited](lens-check.md) | [`graphs/lens-check.noodle-graph.json`](../graphs/lens-check.noodle-graph.json) | defaults in graph |
| [Level check, level-audited](level-check.md) | [`graphs/level-check.noodle-graph.json`](../graphs/level-check.noodle-graph.json) | defaults in graph |
| [Life check, evolution-audited](life-check.md) | [`graphs/life-check.noodle-graph.json`](../graphs/life-check.noodle-graph.json) | defaults in graph |
| [Lights out check, toggle-audited](lights-out-check.md) | [`graphs/lights-out-check.noodle-graph.json`](../graphs/lights-out-check.noodle-graph.json) | defaults in graph |
| [Lissajous check, ratio-audited](lissajous-check.md) | [`graphs/lissajous-check.noodle-graph.json`](../graphs/lissajous-check.noodle-graph.json) | defaults in graph |
| [Luhn check, check-digit-audited](luhn-check.md) | [`graphs/luhn-check.noodle-graph.json`](../graphs/luhn-check.noodle-graph.json) | defaults in graph |
| [Map colouring check, adjacency-audited](map-colouring-check.md) | [`graphs/map-colouring-check.noodle-graph.json`](../graphs/map-colouring-check.noodle-graph.json) | defaults in graph |
| [Mastermind check, key-peg-audited](mastermind-check.md) | [`graphs/mastermind-check.noodle-graph.json`](../graphs/mastermind-check.noodle-graph.json) | defaults in graph |
| [Maze run, solve-checked](maze-solve-audit.md) | [`graphs/maze-solve-audit.noodle-graph.json`](../graphs/maze-solve-audit.noodle-graph.json) | defaults in graph |
| [Menu to plate, checked](menu-to-plate.md) | [`graphs/menu-to-plate.noodle-graph.json`](../graphs/menu-to-plate.noodle-graph.json) | needs Menu photo |
| [Mesh diet](mesh-diet.md) | [`graphs/mesh-diet.noodle-graph.json`](../graphs/mesh-diet.noodle-graph.json) | needs Object photo |
| [Metamorphosis check, transformation-audited](metamorphosis-check.md) | [`graphs/metamorphosis-check.noodle-graph.json`](../graphs/metamorphosis-check.noodle-graph.json) | defaults in graph |
| [Metro map, station-checked](metro-map-audit.md) | [`graphs/metro-map-audit.noodle-graph.json`](../graphs/metro-map-audit.noodle-graph.json) | defaults in graph |
| [Minesweeper check, neighbour-count-audited](minesweeper-check.md) | [`graphs/minesweeper-check.noodle-graph.json`](../graphs/minesweeper-check.noodle-graph.json) | defaults in graph |
| [Mirror check, reflection-audited](mirror-check.md) | [`graphs/mirror-check.noodle-graph.json`](../graphs/mirror-check.noodle-graph.json) | defaults in graph |
| [Molecule check, valence-audited](molecule-check.md) | [`graphs/molecule-check.noodle-graph.json`](../graphs/molecule-check.noodle-graph.json) | defaults in graph |
| [Moon phase check, sun-law-audited](moon-phase-check.md) | [`graphs/moon-phase-check.noodle-graph.json`](../graphs/moon-phase-check.noodle-graph.json) | defaults in graph |
| [Morse check, duration-audited](morse-check.md) | [`graphs/morse-check.noodle-graph.json`](../graphs/morse-check.noodle-graph.json) | defaults in graph |
| [Negative space check, figure-ground-audited](negative-space-check.md) | [`graphs/negative-space-check.noodle-graph.json`](../graphs/negative-space-check.noodle-graph.json) | defaults in graph |
| [Nonogram check, clue-audited](nonogram-check.md) | [`graphs/nonogram-check.noodle-graph.json`](../graphs/nonogram-check.noodle-graph.json) | defaults in graph |
| [One photo, whole campaign](one-photo-whole-campaign.md) | [`graphs/one-photo-whole-campaign.noodle-graph.json`](../graphs/one-photo-whole-campaign.noodle-graph.json) | needs Product photo |
| [Paint mix check, colour-algebra-audited](paint-mix-check.md) | [`graphs/paint-mix-check.noodle-graph.json`](../graphs/paint-mix-check.noodle-graph.json) | defaults in graph |
| [Paint through music, round-trip](paint-through-music.md) | [`graphs/paint-through-music.noodle-graph.json`](../graphs/paint-through-music.noodle-graph.json) | defaults in graph |
| [Palette transplant, re-measured](palette-transplant.md) | [`graphs/palette-transplant.noodle-graph.json`](../graphs/palette-transplant.noodle-graph.json) | defaults in graph |
| [Permanence check, occlusion-audited](permanence-check.md) | [`graphs/permanence-check.noodle-graph.json`](../graphs/permanence-check.noodle-graph.json) | defaults in graph |
| [Perspective check, convergence-audited](perspective-check.md) | [`graphs/perspective-check.noodle-graph.json`](../graphs/perspective-check.noodle-graph.json) | defaults in graph |
| [Pet portrait, likeness-checked](pet-portrait-studio.md) | [`graphs/pet-portrait-studio.noodle-graph.json`](../graphs/pet-portrait-studio.noodle-graph.json) | needs Pet photo |
| [Photo to 3D splat](photo-to-3d-splat.md) | [`graphs/photo-to-3d-splat.noodle-graph.json`](../graphs/photo-to-3d-splat.noodle-graph.json) | needs Object photo |
| [Photo to editable layers](photo-to-editable-layers.md) | [`graphs/photo-to-editable-layers.noodle-graph.json`](../graphs/photo-to-editable-layers.noodle-graph.json) | needs Photo |
| [Photo to game-ready mesh](photo-to-game-ready-mesh.md) | [`graphs/photo-to-game-ready-mesh.noodle-graph.json`](../graphs/photo-to-game-ready-mesh.noodle-graph.json) | needs Object photo |
| [Photo to scene mesh](photo-to-scene-mesh.md) | [`graphs/photo-to-scene-mesh.noodle-graph.json`](../graphs/photo-to-scene-mesh.noodle-graph.json) | needs Scene photo |
| [Phyllotaxis check, golden-angle-audited](phyllotaxis-check.md) | [`graphs/phyllotaxis-check.noodle-graph.json`](../graphs/phyllotaxis-check.noodle-graph.json) | defaults in graph |
| [Pictogram check, meaning-audited](pictogram-check.md) | [`graphs/pictogram-check.noodle-graph.json`](../graphs/pictogram-check.noodle-graph.json) | defaults in graph |
| [Pigpen check, cipher-audited](pigpen-check.md) | [`graphs/pigpen-check.noodle-graph.json`](../graphs/pigpen-check.noodle-graph.json) | defaults in graph |
| [Pulley check, advantage-audited](pulley-check.md) | [`graphs/pulley-check.noodle-graph.json`](../graphs/pulley-check.noodle-graph.json) | defaults in graph |
| [Punch check, unfold-audited](punch-check.md) | [`graphs/punch-check.noodle-graph.json`](../graphs/punch-check.noodle-graph.json) | defaults in graph |
| [Queens check, diagonal-audited](queens-check.md) | [`graphs/queens-check.noodle-graph.json`](../graphs/queens-check.noodle-graph.json) | defaults in graph |
| [Red reveal, channel-audited](red-reveal-check.md) | [`graphs/red-reveal-check.noodle-graph.json`](../graphs/red-reveal-check.noodle-graph.json) | defaults in graph |
| [Refraction check, displacement-audited](refraction-check.md) | [`graphs/refraction-check.noodle-graph.json`](../graphs/refraction-check.noodle-graph.json) | defaults in graph |
| [Relay drift, hop-checked](relay-drift.md) | [`graphs/relay-drift.noodle-graph.json`](../graphs/relay-drift.noodle-graph.json) | defaults in graph |
| [Repose check, friction-audited](repose-check.md) | [`graphs/repose-check.noodle-graph.json`](../graphs/repose-check.noodle-graph.json) | defaults in graph |
| [Resistor check, value-audited](resistor-check.md) | [`graphs/resistor-check.noodle-graph.json`](../graphs/resistor-check.noodle-graph.json) | defaults in graph |
| [Restore the Photo](restore-the-photo.md) | [`graphs/restore-the-photo.noodle-graph.json`](../graphs/restore-the-photo.noodle-graph.json) | needs Damaged photo |
| [Rhyme check, form-audited](rhyme-check.md) | [`graphs/rhyme-check.noodle-graph.json`](../graphs/rhyme-check.noodle-graph.json) | defaults in graph |
| [River check, safety-invariant-audited](river-check.md) | [`graphs/river-check.noodle-graph.json`](../graphs/river-check.noodle-graph.json) | defaults in graph |
| [Roman check, canonical-form-audited](roman-check.md) | [`graphs/roman-check.noodle-graph.json`](../graphs/roman-check.noodle-graph.json) | defaults in graph |
| [Say it back, transcript-checked](say-it-back.md) | [`graphs/say-it-back.noodle-graph.json`](../graphs/say-it-back.noodle-graph.json) | defaults in graph |
| [Scale check, proportion-audited](scale-check.md) | [`graphs/scale-check.noodle-graph.json`](../graphs/scale-check.noodle-graph.json) | defaults in graph |
| [Score the still, ear-checked](score-the-still.md) | [`graphs/score-the-still.noodle-graph.json`](../graphs/score-the-still.noodle-graph.json) | defaults in graph |
| [Segment check, segment-audited](segment-check.md) | [`graphs/segment-check.noodle-graph.json`](../graphs/segment-check.noodle-graph.json) | defaults in graph |
| [Semaphore check, angle-pair-audited](semaphore-check.md) | [`graphs/semaphore-check.noodle-graph.json`](../graphs/semaphore-check.noodle-graph.json) | defaults in graph |
| [Settle check, density-audited](settle-check.md) | [`graphs/settle-check.noodle-graph.json`](../graphs/settle-check.noodle-graph.json) | defaults in graph |
| [Shadow check, sun-audited](shadow-check.md) | [`graphs/shadow-check.noodle-graph.json`](../graphs/shadow-check.noodle-graph.json) | defaults in graph |
| [Shadow play check, projection-audited](shadow-play-check.md) | [`graphs/shadow-play-check.noodle-graph.json`](../graphs/shadow-play-check.noodle-graph.json) | defaults in graph |
| [Sheet music check, measure-audited](sheet-music-check.md) | [`graphs/sheet-music-check.noodle-graph.json`](../graphs/sheet-music-check.noodle-graph.json) | defaults in graph |
| [Shutter check, exposure-audited](shutter-check.md) | [`graphs/shutter-check.noodle-graph.json`](../graphs/shutter-check.noodle-graph.json) | defaults in graph |
| [Solstice check, tilt-audited](solstice-check.md) | [`graphs/solstice-check.noodle-graph.json`](../graphs/solstice-check.noodle-graph.json) | defaults in graph |
| [Sort check, network-audited](sort-check.md) | [`graphs/sort-check.noodle-graph.json`](../graphs/sort-check.noodle-graph.json) | defaults in graph |
| [Spectrum check, dispersion-audited](spectrum-check.md) | [`graphs/spectrum-check.noodle-graph.json`](../graphs/spectrum-check.noodle-graph.json) | defaults in graph |
| [Spot the difference, diff-checked](spot-the-difference.md) | [`graphs/spot-the-difference.noodle-graph.json`](../graphs/spot-the-difference.noodle-graph.json) | defaults in graph |
| [Spring check, Hooke-audited](spring-check.md) | [`graphs/spring-check.noodle-graph.json`](../graphs/spring-check.noodle-graph.json) | defaults in graph |
| [Squint test, two-distance-checked](squint-test.md) | [`graphs/squint-test.noodle-graph.json`](../graphs/squint-test.noodle-graph.json) | defaults in graph |
| [Stack check, support-audited](stack-check.md) | [`graphs/stack-check.noodle-graph.json`](../graphs/stack-check.noodle-graph.json) | defaults in graph |
| [Stereo check, disparity-audited](stereo-check.md) | [`graphs/stereo-check.noodle-graph.json`](../graphs/stereo-check.noodle-graph.json) | defaults in graph |
| [Storyboard relay](storyboard-relay.md) | [`graphs/storyboard-relay.noodle-graph.json`](../graphs/storyboard-relay.noodle-graph.json) | defaults in graph |
| [Strobe check, acceleration-audited](strobe-check.md) | [`graphs/strobe-check.noodle-graph.json`](../graphs/strobe-check.noodle-graph.json) | defaults in graph |
| [Stroop check, channel-audited](stroop-check.md) | [`graphs/stroop-check.noodle-graph.json`](../graphs/stroop-check.noodle-graph.json) | defaults in graph |
| [Subject anywhere, preservation-audited](subject-anywhere.md) | [`graphs/subject-anywhere.noodle-graph.json`](../graphs/subject-anywhere.noodle-graph.json) | needs Product photo |
| [Sudoku check, constraint-audited](sudoku-check.md) | [`graphs/sudoku-check.noodle-graph.json`](../graphs/sudoku-check.noodle-graph.json) | defaults in graph |
| [Superposition check, amplitude-audited](superposition-check.md) | [`graphs/superposition-check.noodle-graph.json`](../graphs/superposition-check.noodle-graph.json) | defaults in graph |
| [Talking photo](talking-photo.md) | [`graphs/talking-photo.noodle-graph.json`](../graphs/talking-photo.noodle-graph.json) | needs Subject photo |
| [Thermal check, heat-rank-audited](thermal-check.md) | [`graphs/thermal-check.noodle-graph.json`](../graphs/thermal-check.noodle-graph.json) | defaults in graph |
| [Tile check, seam-audited](tile-check.md) | [`graphs/tile-check.noodle-graph.json`](../graphs/tile-check.noodle-graph.json) | defaults in graph |
| [Trajectory check, ballistic-audited](trajectory-check.md) | [`graphs/trajectory-check.noodle-graph.json`](../graphs/trajectory-check.noodle-graph.json) | defaults in graph |
| [Tree-ring check, growth-audited](tree-ring-check.md) | [`graphs/tree-ring-check.noodle-graph.json`](../graphs/tree-ring-check.noodle-graph.json) | defaults in graph |
| [Turnaround check, viewpoint-audited](turnaround-check.md) | [`graphs/turnaround-check.noodle-graph.json`](../graphs/turnaround-check.noodle-graph.json) | defaults in graph |
| [Vanish check, trace-audited](vanish-check.md) | [`graphs/vanish-check.noodle-graph.json`](../graphs/vanish-check.noodle-graph.json) | defaults in graph |
| [Venn check, logic-audited](venn-check.md) | [`graphs/venn-check.noodle-graph.json`](../graphs/venn-check.noodle-graph.json) | defaults in graph |
| [Weave check, parity-audited](weave-check.md) | [`graphs/weave-check.noodle-graph.json`](../graphs/weave-check.noodle-graph.json) | defaults in graph |
| [Word square check, transpose-audited](word-square-check.md) | [`graphs/word-square-check.noodle-graph.json`](../graphs/word-square-check.noodle-graph.json) | defaults in graph |
| [Words only, repainted](words-only-repaint.md) | [`graphs/words-only-repaint.noodle-graph.json`](../graphs/words-only-repaint.noodle-graph.json) | needs Scene photo |

Install: `npm i nanoodle` · `pip install nanoodle`. Run anywhere: [nanoodle-js](https://github.com/nanoodlecom/nanoodle-js) · [nanoodle-py](https://github.com/nanoodlecom/nanoodle-py) · [nanoodle-mcp](https://github.com/nanoodlecom/nanoodle-mcp) · [run-noodle-action](https://github.com/nanoodlecom/run-noodle-action).
