# Image model checks

These 16 exercises compare a generated illustration with a preset answer. Use them to study how a model handles numbers, geometry and labels. The [workflow collection](../../README.md) focuses on tasks you can adapt to your own material.

Each graph keeps its original prompts and the observations from its recorded run. Prices and model availability can change. Open a JSON file with **Load** in the editor to inspect it. A live run can spend balance.

| Exercise | What happened in the recorded run |
| --- | --- |
| [Verify a check digit](luhn-check.noodle-graph.json) | The seven cream tiles read 3141592. The weighted sum was 30. The gold tile showed 0, which kept the total a multiple of ten. [Notes](luhn-check.NOTE.txt) |
| [Decode a seven-bit message](hamming-check.noodle-graph.json) | The Lantern row read 0110011, with ivory for zero and black for one. It carried 1011. Both readings matched the plan. [Notes](hamming-check.NOTE.txt) |
| [Read a digital clock](segment-check.noodle-graph.json) | Three zeros and a nine glowed red on the display. Both readers left out the faint outlines of unlit bars, including the middle bar on each zero. [Notes](segment-check.NOTE.txt) |
| [Sort a library shelf](dewey-check.noodle-graph.json) | The KITCHEN shelf placed SUPPERS at 641.5 before FEASTS at 641.508. It also put BROTHS at 641.09 before SAUCES at 641.1. [Notes](dewey-check.NOTE.txt) |
| [Compare piles of material](repose-check.noodle-graph.json) | The edit lowered the sand and marbles too far while leaving the gravel alone. The second report stopped mid-sentence, so that comparison came from the pictures. [Notes](repose-check.NOTE.txt) |
| [Compare light at a distance](falloff-check.noodle-graph.json) | After the edit, the three cards went from white to light gray to mid gray. The fourth card disappeared behind the screen, so the reader couldn’t check its shade. [Notes](falloff-check.NOTE.txt) |
| [Check a DNA tile diagram](dna-check.noodle-graph.json) | The FERN picture had two rows of eight tiles and two gold stars. The upper star sat at the left end and the lower star at the right. [Notes](dna-check.NOTE.txt) |
| [Lay out a month](calendar-check.noodle-graph.json) | Both pictures got all 28 dates right on VELVET MONTH. It starts on Monday and ends on Sunday. This case has no empty cells to place. [Notes](calendar-check.NOTE.txt) |
| [Read color bands](resistor-check.noodle-graph.json) | All the color sequences matched. The faint lavender stripe was read as violet, and the picture showed the three bodies end to end instead of side by side. [Notes](resistor-check.NOTE.txt) |
| [Check a paint chart](paint-mix-check.noodle-graph.json) | Adding white gave pale pink and pale blue. With black, the results were maroon and navy. All four mixtures looked uniform. [Notes](paint-mix-check.NOTE.txt) |
| [Trace a woven pattern](weave-check.noodle-graph.json) | All 20 crossings alternated in both pictures. Small pieces of extra rows were visible along the top and bottom edges. [Notes](weave-check.NOTE.txt) |
| [Write Roman numerals](roman-check.noodle-graph.json) | For 944, the plaque read CMXLIV. The three pairs stood for 900, 40 and 4, and the edit preserved all six letters. [Notes](roman-check.NOTE.txt) |
| [Compare liquid in narrow tubes](capillary-check.noodle-graph.json) | BLUE BENCH called for the thinnest tube in position three. It appeared in position one. Two liquid levels still matched their planned heights. [Notes](capillary-check.NOTE.txt) |
| [Read a tree’s rings](tree-ring-check.noodle-graph.json) | The plan had nine rings. The first reader found 12 by counting faint lines inside broad bands. After the edit it found 10 and called them all medium width. [Notes](tree-ring-check.NOTE.txt) |
| [Trace a sorting network](sort-check.noodle-graph.json) | The four digits kept their colors through all three steps. Each intermediate column matched the sorting rule, and the second image preserved the whole sequence. [Notes](sort-check.NOTE.txt) |
| [Balance a stack of objects](stack-check.noodle-graph.json) | The stack went from crate to lunchbox, book, tin, platter and pot. All six supports matched, although the reader called the platter a saucer. [Notes](stack-check.NOTE.txt) |

## Reproduce the offline checks

Seven of these graphs have saved simulations. Follow the [Python setup](../../CONTRIBUTING.md#offline-checks) and run `python3 scripts/check-simulations.py` from the repository root. The simulations use prepared responses on a local server. They test the wiring and scoring rules. New images still need independent inspection.
