# Does a passing review stop the next model call?

Open [Fold a sheet twice and check the dots](https://nanoodle.com/#library=fold-check) and follow the wires without choosing **Run**. A full run can spend model credit.

1. Choose **Start with First reading instructions**. **Next** takes you to **Second reading instructions**. Both readers get the same request. Use the step menu to find **Rate the first attempt**.
2. Open **Connections**. Two inputs feed this rating. It has no outgoing wire, so its answer ends here.
3. Go to **Write repair instructions**. Follow its incoming connection back to **Findings and review**. This step contains the first comparison.
4. Follow the instructions forward to **Revise the drawing**. The model requests another picture even when the comparison says the first one is right. In that case the instruction asks for an unchanged copy.

The two branches can run at the same time. The order of the steps in the menu helps you read the workflow. It doesn't decide whether a branch runs. Some original run notes call the editor “gated” because the result changes what the editor asks for. That still sends a request.

## Keep both drawings

If you decide to run the [paper fold recipe](../recipes/fold-check.md#use-the-terminal), its command saves both pictures during the same run. You can do the following comparison without another model call.

1. Read `out/step-director.txt` for the folds. Make the folds on paper and mark the side that should face up.
2. Open the picture whose name starts with `step-paint`. Compare each square with your paper before reading `step-checker.txt`. Did the review catch the same mistakes?
3. Put the picture that starts with `step-fix` beside the first one. Check all four squares again. A revision can undo something the first drawing got right.
4. In the terminal, compare **Rate the first attempt** with **Check the second reading**. The rating describes the first picture. The second reading concerns the revision.

If you only want to read about a past run, start with the examples below.

## Check the check

| Example | What happened on the first attempt | What to check in the revision |
| --- | --- | --- |
| [Paper folds](../recipes/fold-check.md) | Two blank squares got credit. All four squares showed the wrong side, so the score should have been zero of four. | Check both the paper side and the dot. [Try the folds on paper](../graphs/fold-check.NOTE.txt). |
| [Puzzle cube](../recipes/twist-check.md) | The first picture kept all three center colors but misplaced other stickers. | Recheck the centers. The second drawing improved two faces and turned the top center green. [Compare both scores](../graphs/twist-check.NOTE.txt). |

The same cost question comes up when a model [records a second reading](../recipes/rhyme-check.md), [plays another chord](../recipes/chord-check.md) or [makes a second video](../recipes/permanence-check.md). Compare the two outputs yourself. A model can give an accurate label and still count incorrectly.

## When a decision really does skip work

[Follow the three-writer example](https://nanoodle.com/guide/graph-format#choose-a-writer). Each Yes or No output leads to a different path. Only one writer answers the request. You can inspect all three paths for free.
