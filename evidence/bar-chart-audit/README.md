# Proofread a bar chart

Can you find the five changes needed before this slide goes out? Compare the chart with the [source table](coffee.txt) below. Then try the [recipe](../../recipes/bar-chart-audit.md).

![A Sunday orders chart for six drinks. The Latte bar says 86 and the Flat white bar has no printed value.](coffee.png)

| Saturday orders | Espresso | Latte | Cappuccino | Flat white | Cold brew | Mocha |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Cups | 27 | 68 | 45 | 31 | 84 | 19 |

<details>
<summary>See the five changes</summary>

| Item | Printed | Source | What to do |
| --- | --- | --- | --- |
| Title | Sunday orders | Saturday orders | Confirm the reporting day. |
| Latte | 86 | 68 | Correct the value and redraw the bar. |
| Cappuccino | Absent | 45 | Restore the missing category. |
| Flat white | No number | 31 | Check the underlying data before adding the label. |
| Filter | 44 | Absent | Confirm whether it belongs in the report. |

Mocha moved but kept its value. The workflow compares names in any order.

</details>

## Try your own

Upload one bar chart with clear printed values. In **Source table**, paste the title and unit followed by one `name: value` line for each category. Use data you may share with a model. Check the **Chart** and **Source** columns before changing the chart. A question mark means the model could not read a value. Make sure each category has a complete row before acting on any corrections.

Run the [workflow](../../graphs/bar-chart-audit.noodle-graph.json) from the repository root with a configured NanoGPT account. Running the model can spend credit.

```sh
nanoodle-py run graphs/bar-chart-audit.noodle-graph.json \
  --input chart.image=@evidence/bar-chart-audit/coffee.png \
  --save-step checker --out ./out
```

Find the report in `out/step-checker.txt`. For the other charts, change the image filename and add the corresponding source file, such as `--input brief.text=@evidence/bar-chart-audit/seats.txt`.

The labels can all match on a misleading chart. Check bar lengths, axis scale and the source itself separately. Use a short, single-series chart with distinct labels. Grouped bars, stacked bars and cropped or illegible images need manual review.

## Which prompt worked best?

On 2026-12-26 we tried four versions on the same coffee chart with Tencent HY 4.1 Flash at temperature 0. We wrote down the expected results before running the model. To pass, a version had to return all nine rows with no extras. Each row had to match on action, item name, chart value and source value. The [scorer](score.py) ignores row order, surrounding spaces, thousands separators and trailing decimal zeros. It counts duplicate rows as extras.

| Approach | Tokens allowed per call | Correct rows | Issues found | Metered USD |
| --- | ---: | ---: | ---: | ---: |
| Direct comparison | 1,600 | 9/9 | 5/5 | $0.000236 |
| Transcribe, then compare | 1,600 | 5/9 | 3/5 | $0.000384 |
| **Shorter direct prompt** | **1,600** | **9/9** | **5/5** | **$0.000214** |
| Original direct prompt with a higher limit | 4,096 | 9/9 | 5/5 | $0.000233 |

The transcription was correct. The second call stopped halfway through the Flat white row, so that incomplete alert and the missing Filter row both cost points. The shorter prompt cost the least of the three complete runs. We kept it and tried it once on each of two new charts.

| Chart and source | Checks passed | What the model reported | Metered USD |
| --- | ---: | --- | ---: |
| [Seats filled](seats.png) · [source](seats.txt) | 7/7 | No alerts on the clean horizontal chart, despite a different row order and 75.0 in place of 75. | $0.000231 |
| [Packing line](depot.png) · [source](depot.txt) | 6/6 | Caught both errors. The unit was kits instead of cases and Bay 2 showed 967 instead of 976. | $0.000165 |

The small sample uses clear, original charts. Results can vary with the image and model. Charges above are rounded to six decimal places. One setup request used an unsupported reasoning setting and produced no comparison. We excluded it from scoring.

The [prompts and recorded answers](trials.json) include the partial report. From the repository root, run `python3 evidence/bar-chart-audit/score.py` with Python 3.11 or later to check the six reports offline. The [workflow test](../../test/validate_bar_chart_audit.py) also checks that the model gets the correct image and table, and that a missing image stops the run before any model request.
