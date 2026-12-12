# Does a passing review stop the next model call?

Open [Fold a sheet twice](https://nanoodle.com/#library=fold-check) and follow the wires without choosing **Run**. A full run can spend model credit.

1. Choose **Start with Paper setting**. Use the step menu to find **Rate the first attempt**.
2. Open **Connections**. Two inputs feed this rating. It has no outgoing wire, so its answer ends here.
3. Go to **Write repair instructions**. Follow its incoming connection back to **Findings and review**. This step contains the first comparison.
4. Follow the instructions forward to **Revise the drawing**. The model requests another picture even when the comparison says the first one is right. In that case the instruction asks for an unchanged copy.

The two branches can run at the same time. The order of the steps in the menu helps you read the workflow. It doesn't decide whether a branch runs. Some original run notes call the editor “gated” because the result changes what the editor asks for. That still sends a request.

## Check the check

| Example | What happened on the first attempt | What to check in the revision |
| --- | --- | --- |
| [Paper folds](../recipes/fold-check.md) | Two blank squares got credit even though the wrong side faced up. | Check both the paper side and the dot. [Try the folds on paper](../graphs/fold-check.NOTE.txt). |
| [Puzzle cube](../recipes/twist-check.md) | The first picture kept all three center colors but misplaced other stickers. | Recheck the centers. The second drawing improved two faces and turned the top center green. [Compare both scores](../graphs/twist-check.NOTE.txt). |

The same cost question comes up when a model [records a second reading](../recipes/rhyme-check.md), [plays another chord](../recipes/chord-check.md) or [makes a second video](../recipes/permanence-check.md). Compare the two outputs yourself. A model can give an accurate label and still count incorrectly.

## When a decision really does skip work

[Follow the three-writer example](https://nanoodle.com/guide/graph-format#choose-a-writer). Each Yes or No output leads to a different path. Only one writer answers the request. You can inspect all three paths for free.
