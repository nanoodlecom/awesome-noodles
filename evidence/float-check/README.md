# Load the midnight ferry

[Play one crossing without spoilers](https://nanoodle.com/examples/library/play/float-check/) · [Open the recipe](../../recipes/float-check.md) · [Get the graph](../../graphs/float-check.noodle-graph.json) · [Offline player](ferry.html)

The frog choir has a wedding to reach. Your toy ferry must fit between a low stone arch and a reef. Choose exactly three crates. Each point of cargo lowers the boat one mark. Start at **2** and reach **15**.

![A ferry waiting to depart. A is a veil weighing 2, B a trumpet weighing 3, C fireflies weighing 5, D a cake weighing 6 and E a tuba weighing 9.](dock.webp)

Can you get through with the cake on board?

<details>
<summary>Check my crossing</summary>

**ACD** fits. Add 2 for the empty ferry, 2 for the veil, 5 for the fireflies and 6 for the cake. That gives **15**.

Try the other two outcomes. **ABC** gets 12, so the roof bumps the arch. The sample ticket **ACE** gets 18 and the hull scrapes the reef.

![The loaded toy ferry reaching mark 15 under a stone arch at Moonmarsh](crossing.webp)

</details>

## Play offline

Download [ferry.html](ferry.html) and open it in a browser. Choose three crates and press **Cast off**. To bring in a new round, choose **Paste a log** and paste the full **Crossing log**. The player checks all ten totals and outcomes locally before using the stories. The boat’s motion illustrates the result. These invented units apply only to the game.

## Make a round in Nanoodle

1. In **Cargo list**, change Gate to 16. For a new scene, keep the eight lines. Use whole numbers from 0 to 999 for Empty and Gate. Give each crate a weight from 1 to 99 and a different English name of up to 16 letters.
2. In **My ticket**, type three different letters in alphabetical order and the mark you predict. The ticket stays out of the model request.
3. Run once. For a surprise, copy **Crossing log** into the player before reading it. The full log lists all ten outcomes. Find your letters to check one by hand. Below Gate means ARCH, above means REEF and a match means PASS. If the log stops at the ticket, the model gave no endings.

For a rematch in the same editor session, change only **My ticket**. Check that the estimate says **no paid steps** before pressing **Run**. A fresh terminal run requests new endings.

## Comparing the logs

On 26 December 2026 we ran one Mistral 5 Flash call per log. Each run used low reasoning effort, temperature 0.3 and a limit of 1,800 tokens. We wanted ten distinct loads, ten correct marks and results, and at least eight stories that involved a loaded item and made the outcome clear.

| Log | Correct crossings | Right cargo | Right cargo and outcome cue | Different openings | Cost in USD |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Moonmarsh, first prompt](baseline.txt) | 10/10 | 9/10 | 6/10 | 10 | 0.000248565 |
| [Moonmarsh, named cargo and obstacle](moonmarsh.txt) | 10/10 | 10/10 | 10/10 | 8 | 0.000256980 |
| [Moonmarsh, more varied reporting](radio.txt) | 0/10 | 0/10 | 0/10 | 0 | 0.000580110 |
| [Snowcone Bay, same rules as run two](snowcone.txt) | 10/10 | 10/10 | 10/10 | 9 | 0.000365280 |

The first BDE story turned a veil into a seaweed wig. BDE carried a trumpet, cake and tuba. We asked for the exact name of a loaded item and an explicit obstacle or arrival. BDE’s cake lost a layer of sugar on the reef.

All seven reef stories still used the verb “scrape”. We asked for more variety. The runner marked that call complete but returned no endings. We scored it zero and kept the second prompt.

For a fresh test at [Snowcone Bay](snowcone.txt), we changed the scene, every weight, Empty and Gate. Both ABE and ACD hit 17. The jukebox made it to the penguins’ sunrise dance on one crossing and the kites tangled in an arcade banner on the other. All six reef endings still used “scraped the reef and ended”.

The runner reported **$0.001450935** for all four calls, including the empty reply.

### Check a log yourself

With Python 3, run the following from this folder. To check your own result, substitute the file `step-j1.txt` saved for **Crossing log** by the [recipe commands](../../recipes/float-check.md#use-the-terminal).

~~~sh
python3 score.py moonmarsh.txt
~~~

The [scorer](score.py) adds each set of three weights to Empty. It prints the answer key first. A missing or repeated load loses that row. The mark and outcome must both match.

The writing checks look for the name of a loaded item and no absent cargo, then an outcome word such as “arch”, “reef” or “through”. This can miss a paraphrase or reward a contradiction. After trial two we also counted different opening three-word sequences. That misses repetition later in a sentence.

[Trials and prompts](trials.json) list the changes, settings and individual call costs. The listed winning loads come from the weights even for a failed run. A few samples cannot establish reliability.
