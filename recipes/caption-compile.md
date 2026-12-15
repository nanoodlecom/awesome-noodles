# Compile a scene from JSON

Describe a scene. A compiler turns it into a structured JSON caption, a renderer that eats JSON paints from the data alone, a blind decompiler reads the picture back into the same schema, and the two documents are diffed field by field and repaired.

[Open in Nanoodle](https://nanoodle.com/#library=caption-compile) · [Graph JSON](../graphs/caption-compile.noodle-graph.json) · [Portable link](https://nanoodle.com/#g=H4sIAAAAAAAAA-1b71MjN9L-V7rmC1Dv2IsNuyGGlyoWvDlyLGwBuUrqnA_yTNvWMiP5JBnb2eJ_v-qW5ofNGMjeW6m36vwlYWekVqvV3c-jbs-36DHqdeJI6RRt1Pvnt0imUS9KOlEcueUU6W-d56hcFEeLqHe4H0dL-t9-HI0kZqmNet8ihwsX9aJznU9lhiDAJqgQRkbn8PPdzfVADdQF2sTIYfm2DWeQ-AkG3MwoC9KBVE7TCGdmiZsZTHk-JGLqpFYxCDCoUjQ0ZyIcoHDWD5kKqZz1a7oJQiqcAJFphTRrmEmVQorligZFanngVPJKMBTJg1-fnlqRI9hkgrmIQaiUH7q5hlQnM7KHBWEQUjkaYQpsChguwx803uBUSINpmzZ_54RxMJduAndsmqGROGrDLQoveSSVyMJskgliLKSyjl8m2hhMHKaFrm3oP6JZwsXt5ad7UCJHCyLMLveeaetAK5DOwlwswU2Mno0nPMAbEVqQ6Jnyizzg1HkRFvTMgR5B5wfeSab1A4y04WG4cEZYUHqo02VxgGk7eoqjedQ76O7HEekT9SK_5wkajJ7i4Fe87cq12G_qfvXDj01-dQY2F1kGQ_FAu2ad0YBUrFGujZJq3APashiR4kM6XRD-fCdodAxW5-gmUo3J9OOJA4NpDKNMz9FYEiXgqzD-qAVk0rkMIZmI7GGohUnByrHyB-h0KpY7FubapN6-5e73a7uvjrnafuF9lQWyLA8G-NBogVynmEW96I-WkO_GWd563z5ojTJhJ1Ec2aV1mEe96Dc9Y28sAq9Ypw30xmCC8hHZPtoi3J33r_vw8fay_4m3G0bXwu_u_vaX8_tfbvsXPrbOz77cX95csxMIBTIXY7J7ihnMJyRSCUcrSDWdOZAWcCESly3BzpIJiJUYhhYoDVND06ZG51OKiywDfEQDQ4S5kc6hasPNzJG0m-ur3_gcSUhMc3NhHlI9VzBClaDlZyFJCbOM6TCL9d1E2hDFPYrDbwMFMIisW2Y4iHowiE60QrATbRxkUmEPckzlLGfD5FqnMWB73Ia5MDlgKp02UmQwnWinx0ZMJ-RZI1c4IWTkW6eDKPYLUU4ZGz1TaeNqFLo0ixMOOkd_08IUsrmQCuzMjESCoA3MRZZVgvXwKybOktR_0hOAbwN2vbDONKPpfhQnCJoKg4hjh8acdFqHp_5Jpk1NOz-Tns4MTCdG2GLuVFtJJ1gfHB6tDkzRCZnVhj1KK4cZwggFpa_TQfQUe63b7XZ5WIdBX0tP6fXvYbOUBoI0shQFnqXIY7ORw-_QP9HHqDaQiSFmMXRaB-wXWvkpMfzy5Uv_9vzsrn86iAbqiTzidpah7Q1UC_rrarShL5JJSJGSMux8ojMENcuHaDzSdMBpOAwjS2tIr48e9SDDkaO4Qe8GMSTIyav-yCek-hOeVTlPOav-yM-qPxkZrRxgOsYYJkKN2Z2G-hGL6S2f3rIMRny6Qd8alBlUrs3W8FtnLwjbafAMEB530ZCZshRyuYBdjpidKs_uxLCTIk5hrLMUFQyNnqudvWA17y20yM11f91VCmHWocjBSEt7KjHeTvXM7ezFoDh7EG_QZsn63xNc44IPrnAamqtH3lUYUMhhYu8u5De1dM_kYoiZVmNbAA27Ws8f-UbP4sX_TpvlVdlhOP3NGHE7nf19WseIxKGxbfjCRi1cOlseUzYbGjonxvV2FEe5WNzrB1Q26v1IEGNQWE3ppj8aaUMImel5wKDuUYVBBR8jTRiJoAU_XX3mFIu2TKpFZiZEkX8g404BLZ33-08lfPFR15gh44CHr6MA4J39o0b8kilSvszfPR62P0Rx5DN_1Isa1L715ISZT4kZl0EAHLY_rHA93gHzvApnhX3oNLGMoxfp60XBDj1sFLywpIQrKOZBpQn5z2zFlkrCWelWPuo0sIBOt_uyHcdajzN8N8ZcKtk6aB-9RAYKXSvau0oIKN6KXQqmx4GiS0fkaTMPaEZYaK0z55KQzIUtuaI36BAp39FK9C6Q-nQL0luQbgDp76SCbSgvnZRaYU5JfalnkAgFInEzkRFHRWT8v5LhunUIOV2dKEVJhcpBKq2TKnHF1pliakNJSo_KcQm24ZM2gCKZxIE1TPQccqGWNI4hJRw2xWdh710_lDxwammgTFE5mYgsoJR0mNtwm5GmnOdpyF4MY6bezkJKigjlStxWNdz2hx_zwNIjZoynnquQeOLkPM7-v2MuX2fpGNOVe7FH15EROfqLW92NvX-XXKBarWAEb4nlGFZzQZtlcWYqxDxLRWszmsjImn8V3CRcfShqyGfW2IknJoGLhLQdgzNCeR9PyxiVqgqiY5AjiopiDWkhwzFZKPY8AK5vrom1EDB4GmXRUwZt5JjLEgFH2nA54vAh750pS7ChR4Qz5MDBD5fkeEO0LkRAKwjNUPAV1Bcp9Ky8NNeRv47AVWGmBT8x3IWaTXFN9UmACzuvMpevNbD9qqUKaPthvxltLU6jXkSZp0C8j7D7vIi0E0pPXG3g8lHJTAtAq21CusK-Yl5C89keQ15hixqN-FlLBefFMPifat20JGwVqWDu3sgofjx6mVG8tbJQkgleapVIFFY6g92SKG2E_j2Olf8rwx6v8izTaOM2EBWmfbgJ5vDpsn91AR9_83-04bNwyQQ-EkAFbHMaznYsFfToNOrEJiRwz-YFKBTGj2F3L9J0fSwXAAtgoIAhyYcrWEJPGE8YiG4-_tw_vw9M58tt_65_fU9RLCAnRTljey0k300-xoCZRfh8eXd3ef0TZ5zzm1-u73vQ__XsnOfS5nxA4r9mIrO0ZJh28-kTnUGYXYi2iTZo6eVeEHh1c9uDz2f353-rBNavgr4MWW4-vNwVYCci9YQgOE_IQ8LXL49hZ-VeCI-26broZ_D6e0FzX_7cLTQPKvNTr_SXm7tL8rI1vdcIEUn2J-CLW5TRhUNQKMeTIW3iD64iv23Ni_792eXV2orhjrtmojXG9bYVBup-gspXLH69vz2765VeS77ga5RMjcipybliXpeQycCO0gp3PCj1f133EMaoykH8mdFdhv6Ig2bsiczicCGtszCcuZUrtj9kG8PZx8J1S-HSMt6QKkp7KcGJWScOyDv4e__LfY9lhlqLHlW-_6xGvVtx0oV3_Hfsre-K43_nzwT-FzofYphmM8ub9wFBIjswn6DyttijxsRaMDwgTi3sMzlzFLxeB1b5H_3bi8vz-xjEdJot_UWBbo-UG1NihSVZLIzdIqW96lR0Z9Lqy-r0p0LIpSVedgznVzd3faraOMJP66Bz6Ov0XB7QhXrleD6g_kV9xhFPOIarmztaeYRz3zpR4Q17RZf-k9N9rDBkEBkO5df-XS8cBaGPVolBV_YluILkdJVvPQeaooHUyBH1LUi8l-hNF_tkWLtZVY0Thn6irGjgUWQzJNmeqhDzI0jYFV5bO8VEjmQSkg01esrYFiqZaFKXK9ocAbWI9vuM2ZPzKeEGKVfSRn5BHI6MhQu3x9xHad9BCLsqCNROYaAQWuV9pcbH_DV5IqYYl2Io2nsDFdJ9B3ZPKOb4HrjXg5Mi82tTuOPpsXdvOPGOpA3lZ356dXMLJz7laOP94PS4zH8Nr0JIrL8o1emuq-Ov9bSDatDBWwYdvjioyGEnnBtjnxgUvfH5yW-1yD3ahKRyOlArueJEkH-iEdmpD62BCoFZieBoissg0YaDgiXR-Q1Upw0nI2ks9cEWpwPVbcOJxUQravAtYs58anm6WpHr7P-ZktynqsPna3EhvRfdRaI9dq2d-Dq77Tax2-7Bh9fYrSdCF5eeAfi87TVKq2gur1zPeFqRDz0ni9fUjj0UjeQC7dtZbtUCrditL-k0kNvuD6-UHf8sufUrbSS3oZMVmmx-zl5oGTbZciccZWu4bPmNJcxDpdWKjLfZxsR8W8x8_cW8qka6kgIHA7P37pX9MgHnN7e3_XNy8SC_t22ibetzf00Trex8-CRPLhJX_64VYQqk5-eHdSP7K1F1iSLq1IZr3-FJmUsYzKk2JFR1xWrBGfEvbiMvKSZ6YNDjM1ONgomEH0noJprBNGQRWHoL1klGYAjfzTW8dT3bWK1SxeFnHnQ_M2idcPy7kWBOv6XarzsIPUKWFtYTwuL4hQ0ldZ5-OfJENwxew9A4UBxvbKbnTkOn1YVH_zOL6tS5iiRdISgAKtFievqIZiiczP9k7-s_6Gx9kou1_hBhKaUWu5LmKB2GVtObmlvdxubWQeeVrsz3drfK3_W83OdicFjpbnWbululmn9ZeyuQo5e6XN0G2D54v6Hutu1ybVH0vxdFt12ubZdr2-X6b-tyPftxb9nvCs2tAP-vFgEOmooAB0cb2j__eYurUrz8NfFKi6uR4bxSCHhGiN7S9mqiGIfdDcWPbdtr2_batr22ba9t22vb9tq2vbZtr23b669pe6193vas-fWMBr9OeA-bCO_hh-ZPyepNr-uzq8Z2TVHebK7NvdgGayLE6w2xP899_VeBq80wMUulq3aeYiLTUKd8v18WAJso7xTNNMOFdMt302m2aPmppvXYaROFpmH0jdqEPhKL4uhfM7RMt3tR_WZX7y-tlMuKJPbMvmsdrJLKMrmVrlcyxFpFlzpnVcKyxcmsfWe5G-5kRR4ssmAc8tkeJbSqAh4H6hAX7TofRoEhrn70KAqEa8P5zecvl1f9C49jV7951CRlH9Gk0hNSfndcjeWoK8ZKHsKPKrS6vC5G1weFtwG5msfQqzac80H5O6zCcIMO361wLIdaeOVEVHHXbF5bfYxYXqgHqrpoZdoiPSmAjMtw_HKg-LvS6sHm706qq3oL2GtxpZVd-VfnYP_p6fc4yqR6qH2EnNHvGclJaLTy3ll8QDr12YZL209x5HRtTO0ryzAs1OOr3JF1n4t-Pq1RevkRzEbZB89lhw9SXpK78l3IRtmHz2WvK-QbF28RL_Nxpy78_Xcb5WtNqqiL_PBcZJMmrwod1oX-8Fzo11fNW_5CdqNtj75_-90N2_-xYfvrirwqcWXvnf2GzXdfkVb-gGLj3jsNsbY-a3M4dF8U3RBroYX1pnh4WXhDsK2r9EpAdDcHRKch3N5kFS7GNTlEpyHGmjR5VeqqUzSEWX3wCxHxsnUbIu1t-z_ctP-GIHumyKsiVzffEGT1wY3SCha1Mubp96d_A75KjFMQQwAA) · [Worked check](#check-the-result)

## Try it in the editor

1. Find **Scene brief** on the canvas or use the magnifier beside its name in **Outline**. Describe a still-life scene with four nameable objects, one of them counted (a pair, a trio), one strong colour, and a small sign or label whose words matter.
2. This workflow has 9 model steps. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Read the final field diff against the corrected picture. Every DRIFT names a field the data lost on its way through the render - count the kept fields out of 17 and look for the extras nobody compiled.

The differ compares two JSON documents, not pixels: an object the decompiler names loosely can score a drift the picture does not deserve, and an extra the renderer invented is only caught if the decompiler lists it.

## Check the result

On the full live run the compiled caption rendered EXACT at 17 of 17 fields kept, and the corrected re-render scored CLOSE at 14 of 17: every object, count, colour, position and the FRESH TODAY sign kept, three DETAIL lines drifted on detail choice. [Run notes](../graphs/caption-compile.NOTE.txt#L8)

Read the corrected caption, then look at the corrected picture field by field: count each object, name its colour and zone, and read the sign. Which fields match the data, and did anything appear that the JSON never ordered?

## Inputs

An ellipsis marks a shortened sample. In **Outline**, expand the input and choose **Read text** for the full prompt.

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Scene brief | A small bakery counter in the morning: a loaf of bread as the hero, something bright red, flowers in a jar,… | `brief.text` |
| Ask for the decompile | Decompile this picture into the JSON caption schema. | `ask1.text` |
| Ask for the second decompile | Decompile this picture into the JSON caption schema. | `ask2.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 16 steps. The next table lists the same connections.](maps/caption-compile.svg)

</details>

<details>
<summary>How the 16 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source. **Join text** takes the inputs in the order shown. Its separator can include instructions.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Scene brief | Supply text | — |
| 2. Ask for the decompile | Supply text | — |
| 3. Ask for the second decompile | Supply text | — |
| 4. Compile the brief - GLM writes the JSON caption | Write a response | Scene brief |
| 5. Render the caption - Ideogram 4.6 paints from JSON alone | Make a picture | Compile the brief - GLM writes the JSON caption |
| 6. Decompile the picture - Gemini reads it into JSON, blind | Write a response | Ask for the decompile<br>Render the caption - Ideogram 4.6 paints from JSON alone |
| 7. Join Caption A + decompiled caption | Join text | Compile the brief - GLM writes the JSON caption<br>Decompile the picture - Gemini reads it into JSON, blind |
| 8. Field diff - GLM scores the two JSONs field by field | Write a response | Join Caption A + decompiled caption |
| 9. Join Caption A + field diff | Join text | Compile the brief - GLM writes the JSON caption<br>Field diff - GLM scores the two JSONs field by field |
| 10. Fix the caption - GLM edits the JSON, not a prompt | Write a response | Join Caption A + field diff |
| 11. Render the corrected caption - Ideogram 4.6 paints again | Make a picture | Fix the caption - GLM edits the JSON, not a prompt |
| 12. Decompile the corrected picture - Gemini, blind again | Write a response | Ask for the second decompile<br>Render the corrected caption - Ideogram 4.6 paints again |
| 13. Join Corrected caption + decompiled caption | Join text | Fix the caption - GLM edits the JSON, not a prompt<br>Decompile the corrected picture - Gemini, blind again |
| 14. Final field diff - GLM scores the corrected picture | Write a response | Join Corrected caption + decompiled caption |
| 15. Join Corrected caption + final diff | Join text | Fix the caption - GLM edits the JSON, not a prompt<br>Final field diff - GLM scores the corrected picture |
| 16. Compiled exactly - audited | Choose a label | Join Corrected caption + final diff |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 4. Compile the brief - GLM writes the JSON caption | `z-ai/glm-5.3-flash` |
| 5. Render the caption - Ideogram 4.6 paints from JSON alone | `ideogram/v4.6` |
| 6. Decompile the picture - Gemini reads it into JSON, blind | `google/gemini-3.8-flash` |
| 8. Field diff - GLM scores the two JSONs field by field | `z-ai/glm-5.3-flash` |
| 10. Fix the caption - GLM edits the JSON, not a prompt | `z-ai/glm-5.3-flash` |
| 11. Render the corrected caption - Ideogram 4.6 paints again | `ideogram/v4.6` |
| 12. Decompile the corrected picture - Gemini, blind again | `google/gemini-3.8-flash` |
| 14. Final field diff - GLM scores the corrected picture | `z-ai/glm-5.3-flash` |
| 16. Compiled exactly - audited | `perplexity/pplx-decider-v1.2` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_caption_compile.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_caption_compile.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/caption-compile.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/caption-compile.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves earlier results without repeating the model calls.

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named file. Describe a still-life scene with four nameable objects, one of them counted (a pair, a trio), one strong colour, and a small sign or label whose words matter.

**Scene brief** → `input.txt`

~~~text
A small bakery counter in the morning: a loaf of bread as the hero, something bright red, flowers in a jar, and a little chalkboard sign with today's word on it.
~~~

Add this option before `--out` in one command below.

`--input brief.text=@input.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/caption-compile.noodle-graph.json \
  --save-step paint1 --save-step paint2 \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/caption-compile.noodle-graph.json \
  --save-step paint1 --save-step paint2 \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths and final text. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 5. Render the caption - Ideogram 4.6 paints from JSON alone | Picture · `step-paint1` |
| 11. Render the corrected caption - Ideogram 4.6 paints again | Picture · `step-paint2` |
| 16. Compiled exactly - audited | Read in the terminal |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
