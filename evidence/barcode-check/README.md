# Catch a shelf label mix-up

Four soaps are waiting to go on the shelf. Only one label agrees with both the stock record and the supplied scanner reading. Which one?

![Four soap labels with a product name, barcode and a row of printed digits on each.](soap.png)

| Product | Stock record | Supplied scan |
| --- | --- | --- |
| Clay Soap | 004927139027 | 004927138600 |
| Mint Soap | 004927138600 | 004927138600 |
| Pine Soap | 004927139713 | 004927138846 |
| Oat Soap | 004927138846 | 004927138846 |

<details>
<summary>See the four decisions</summary>

| Product | Action | What to check |
| --- | --- | --- |
| Mint Soap | MATCH | The printed digits and the supplied reading both match the stock record. |
| Oat Soap | FIX PRINT | The digits under the bars end in `318846`. Both the stock record and the scan end in `138846`. |
| Clay Soap | RESCAN | The printed number is correct. The scan returned Mint Soap’s number. Check which label you scanned. |
| Pine Soap | CHECK BOTH | The printed digits and the scan agree with each other. Both belong to Oat Soap. |

</details>

## Check your own labels

Open the [recipe](../../recipes/barcode-check.md) and upload a clear photo of one to four product labels. Include the names and every printed digit. Use only material you can share with the provider.

In **Stock list**, keep the [sample heading](soap.txt) and replace every sample row. Use a unique product name as printed on each label. Copy each code as text, including zeros at the start. Enter the scanner reading from the same label if you have one. Use a dash when you don’t.

```text
Product | Stock | Scan
Mint Soap | 004927138600 | -
```

The model reads visible text and compares it with your table. **It cannot tell you whether the bars will scan.** Check each result against the original before reprinting. If the report stops early or a number is unclear, review that label by hand. Confirm discrepancies with a real barcode reader.

Try replacing every scan with a dash. A printed match should now say `PRINT OK`. Clay Soap’s problem is impossible to catch from its printed digits alone.

To run the [graph](../../graphs/barcode-check.noodle-graph.json) with the samples from the repository root, use either command with a configured NanoGPT account. Model calls can spend credit.

```sh
nanoodle-py run graphs/barcode-check.noodle-graph.json \
  --input photo.image=@evidence/barcode-check/soap.png \
  --save-step checker --out ./soap

nanoodle-py run graphs/barcode-check.noodle-graph.json \
  --input photo.image=@evidence/barcode-check/paper.png \
  --input setting.text=@evidence/barcode-check/paper.txt \
  --save-step checker --out ./paper
```

Open `step-checker.txt` in the chosen output folder to read the report.

## What we measured

We made three fictional label sheets, wrote down the printed digits and set the expected actions before testing. The stock rows are in a different order from the pictures. Each bar pattern was encoded separately from its printed number.

The [offline checker](score.py) feeds the ten known bar regions to OpenCV’s UPC-A decoder. OpenCV 5.1.0 read all ten from the supplied rectangles. An initial attempt at automatic detection in tight crops returned no codes. The sample readings establish what those pixels encode. Physical print quality and real scanner behavior still need checking.

On 26 December 2026 we ran Tencent HY 4.1 Flash once per version at temperature 0. A sheet passed only if it returned the header, every expected product, all three code fields and every correct action, with no extra rows. The scorer ignores row order and spacing around fields. Dropping one leading zero fails the row.

| Soap sheet | Token limit | Exact rows | Correct actions | Issues caught | Metered USD |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original prompt | 2,304 | 2/4 | 2/4 | 1/3 | $0.000370 |
| **Shorter prompt** | **2,304** | **4/4** | **4/4** | **3/3** | **$0.000276** |
| Original prompt with a higher limit | 4,096 | 4/4 | 4/4 | 3/3 | $0.000325 |

The first answer stopped after writing the name of the third product. It missed the problems with Pine Soap and Oat Soap. Both alternatives completed the report. We chose the shorter prompt because its measured cost was lower on this sheet.

### Two new sheets

| Labels and stock list | Exact rows | What happened | Metered USD |
| --- | ---: | --- | ---: |
| [Stationery](paper.png) · [list](paper.txt) | 3/3 | With all scans withheld, the model left three dashes, flagged the absent Grid Pad number and caught Dot Pad’s number under Line Pad. | $0.000297 |
| [Tea](tea.png) · [list](tea.txt) | 3/3 | The three printed numbers and supplied scans matched. There were no false alerts. | $0.000200 |

The five calls cost $0.001467 in total, rounded from the reported charges. Each version ran once on each listed sheet. The examples are small, flat and evenly lit. We haven’t tested reflective wrappers, curved bottles, crowded shelves or repeated product names.

## Check the results offline

The [recorded reports and scores](trials.json) include the incomplete answer. With Python 3.11 or newer, run the first command to compare all saved reports against the known labels. The optional second command also decodes the sample bars. We used `opencv-python-headless` 5.1.0.95 and NumPy 2.4.6.

```sh
python3 evidence/barcode-check/score.py
python3 evidence/barcode-check/score.py --scan
```

The [offline workflow test](../../test/validate_barcode.py) also checks the barcode pixels, captures the request sent to a local test server and verifies that a missing image stops the run before any model call.
