# Split a texture into material maps

Describe one material surface. Paint its flat colour texture, decompose it into a 2x2 sheet of basecolor, normal, height and roughness maps, then check the channels agree feature by feature.

[Open in Nanoodle](https://nanoodle.com/#library=material-maps) · [Graph JSON](../graphs/material-maps.noodle-graph.json) · [Portable link](https://nanoodle.com/#g=H4sIAAAAAAAAA-1cW3PbOLL-K116sV1LKbEd72Zkl6sUW0m860vKdmYrdbwPkAhJGFOABoCsaKfmv5_qboAEJcqXuWydPeWXGYckmkCj--uvG0390npodXezlja5dK3u__zSUnmr2xrutrKWX84k_m2mU6l9K2t9b3Xfvc1aS_zf26w1UrLIXav7S8vL777Vbd3MCuVBAP5zbiUo7Q1MhZdWiQKmYubu9J0-lW5o1UCC0bK66-Z2JIayA1-E0h6UdzAqhIehKczcRpEZ5HJopjPjJCjPLxCw930P3ERKD2YEA-EkDrIZaGOnoshgItV44kHoHKyZjydaOkfTycBPpIbhRA7v8U8YToTWsnAgxlZKGElBCxks458dXMGNF9bDQvkJXMT5D6ySow5cS5GTpJHSvGYQ8xy1MhZKO89vMdbKoZc5z7oL8kHa8hUg-CknphJmximvjAalQRQFjFAZP89FboX2PP-wTFpeWGl9GUqPASV4F-7zsEoV4XHcjOEEnybtK63cJCOxPL_42Az10Po1ay1a3f29t1lLiykaCqtlIq1s_ZoFQ3JDqWVlS2QoqSH97YcmQ-rBQgqPknIw4h5mhdD30UTASanZOEbWTCFXqMxiCWJgHmQGI1UUuAhc42JiCgnu57mwEkZWTGUXFsJOYary9sCahYaFMTnvZWH0GCbGqn8b7UUBYyuU7sClFJaEzWczacGyBtF4rVBO5nCvjQfnhc7xtTNr5jkaIu1htOoeCcdLhVlIC4UcBSG5lDMwMzRDK4b3YOVQOhRLxk2LMCbvwJlm25Haox_g0Jko8D9-OIGFsRrQMwrpZbEENzXGT2jzCvkgCzThpRTW4cxGUvp0St7MQOZjmbFNgJsVSnvSPukgiytFcT-J8Vjm6fCB8d5MgwRRLWBsjXmQtB8yqDgX9h7QJjVMjXMZODNKHLMDJ-zueGUmvJdWr6gSjC6WpfW9rayv7omVBQp332R_74MB7jZD2T-t8pLeiy7s5vZBLmFk0BCUg5ka-tQJkmn03H14ToZh1VTYUo2t5lMU0-AOf230h6nJZdHqtv7dFurNuJi2Dzr77VEh3KSVtdzSeTltdVvfzBzQwHm6QQ3xZR3A27gp6kGCYPXQFNGEyI1WQRj8RCC-Id4o6zwM0MzQJHIQDsQKKNNuEZCW4Bys10qdS4tegWgL2yJi1VTM0FQCXBFK6hxtJ4XncucRCMPUdjpQbc1F77Z_fdY7h5Pe9Wni76PCLHj6Awk_zfMxzpvxt4v43S5HdkkJbmKsB9zAcuuiSjr49Md-7_brdf-mC_K7IKg5KFUVQNtloOfTAfmMYk81NpcsjFWO8h3-e9qBKy2hUFqCFMNJF7aOePBxB46CwGNow1GK_qSJBMgyvDgrhEIIs7nr1vEphZmIGZWfJy5LmncGjD7O4HP_7NPn2y4cXffObvqnGZz3f-yfg7Fw3T_p39z0T48zuPl6_bF30senrr5--ox3by6urm4_H291ggRQjqMgL2bLlTE4CYNubq2ZM2pGdW6LRjhVDuKMhE7REm-EmaFBIQy2yaYZFpXjFex04qzxUhXeYHsV60gdiE3kUbRAFDwzhXIThDEE2lI4r3unA72hxTG4rIPSJoBCGEzn7ELCQyGF82Rz5XJqF6ul1C6TmslD0sv8crLQ8963q6-3lX1SoEH72op3Ko7UJjtAy0i5El4j06m5aLATerhy1vI6D6g57RYxpKu5n819OR0yX-XATcRMIi_zRDNk4WT3TlfOeIQ-cnynS4e707sbXOL3G-ud3vsTZe__ibLf_YmyD_5E2f9pW2xlran4fmvupXat7g8Ypa0Uzmilx_3RyFiM9IVZhDC-976BTQyFzaENn84v6E-XchGMwerfkiJ1DMa7B29_rdjvUvtJQ7R_38x-Xx7tYwTm6Gy3HMcauRb1a6Gy2xi_MBQxSxPweOAREeU5aEdkjRnDrJgjSSjE0sw9wVAM2leXfQT06cxToBUa1FSMJdDCeRGRuccAvOXgQ--mf3J1fnVdLrfNwSXJDwuxlBYE7J8G0iEtDEWBKVAxkLkJcf9mYhZ1mlTqoRA-C6nFy7MKjqTehPAa8iVhc5mXaZ3iFCxcjRrOILcC0xBUPN7X-DQaHi3MpVSYoP5UTumStCOeoHyQKEWNRnMnM8TY3CwKdIECXaIbVZRy6qvL828duDThaWQv_LfSY_p7osYTGs63xgWxdW0glzM_geFcUiYh9BLulc7DjrBb8pzZGvCxkLigI5HCDG6Xl5ZJIcVbjJCXV7cYJVkdIflRLu5sWA3iCc5Tki76mvOKLs4MjYOmWEhcJE93QCyM_uSNUtqpnJ0nsvgyXKFW-A7ZaEyyrBhbMZuQkJmVYjooZOd3YMttdFr2BAYX8luHaVpU1pPoQv5SoQu5EuPL7t7eowAzlV68mc6dbNOgN6i6tjftKIJn1uq2GmbP9RmitRGxoQ0Xc5dk_UNhH2RTmrP717ch7Xr7_ncnOrP2VNyjT25Kder5wfZzQS8BuDZsjHXQboQ_HFIPfNCOiMjxjxBxhwGwqcaVgiVyZTsfEhTXEFPmyhsbgJPStbBst7I1aY5GbrZeQMMXBTDDyFxBI4bobKXkBE6iR2AqOFhirW-iNKf1xICzGDHQgrdcDALkhQGDb6--wHn_Iyq3RPYuV6R4CXlVQPROFqMM5hprT2OZZ5wMlgQ7hqe0VIZVBU-5K-oW1z3XBBl5J77-Omzu5dX1Re8cLnpfurgUfIX2bTdDG6moR1Me2oGPJB19vjRJSloQ5nhsG8cOirmE7etPH2B3733G_9k7ONjpQL9e9JvNqDwjEtbsXbKRcXk4UzbKcixDJmXmg_l0Bts40hVmhtbAaftgGbwELakNVuY5Gqs3C5wvKZ_zRirOrNzyBmkWLgSx3Mx20ENKPyhXgO_PpfawjYOUfpDWSZqAy2BiisIsaCS7UhxGfI62Ct_QgQ_FXGZYY5wV-H-l72kPuWiUKJbkMmS3EZlX4iajf1XhK4PgckFJWUxJomGTbXy4ur29uojWGTAgWMfYiqUbYsUtqVo0WkZ_tZr71IbWt5M4HO2FxsrjYoJgwDVhZSkwS-cP1_TvyAvDoEGByXE5CGuMNIhVz1Y7VZTyLjvwyYolR1VWKOnuJQqL_kTId9m_uVlX2pOVnd-iNwLaR9R2GCF4o44OQen2QPoFEb9IWf4I1fTWqvVYZ2L2edO76JfBKJT7-RrpiuJKocYaz11QjVUZpXYeoJelcMb2KdclvFsj8JX6yknCR2MHKu8G4lSypkIMZIFHC8oXGCIXGA-mwt47PgzA18ZNwlJNwu8aqFQSwR7jU_QPbbx0WHB_QHIoNS2Asq6MT1FcBg_S5mroHRHBocE9bYObSXFPlWGk63MfCYL7PTTthjLUNAIzU2McfRlVI0JU8SGM3oEQ_fD-RUwtjHyMoPEpXDh7m7lAzqCPp1CDuSpiDovLqyiblSJvpGx7-4-XpsfGjAv5ZiynSqv2fuf9k7Qt1MVX-Rolh0zJyc7SKhFDPHFk9kBhc_rDYIkNjcLhBtWPCtBzNvIaTOKcrDvnvMhhEOqkFJYa-Rlsl860k9YqHiEQ2xja2iMxVcVyp17JaA4sK1WNjUCaVYeCCC4xQU1xtXacyCK21ShNgLCQKfSy0jayrCXXhBmaPvf7gbbWy-9fkPz-2P_WhQVSUCLTJSKJoZ-LAs-iJmbhOkz-Ygno5Or6un9yCws8NqBkvg6VbC64Q3SDAv5yFhmfCIzyEP55fXX5ia1goZyEbariPzYb5XY4dPVu-kw7c-W80kO_lh7A0sxhiJwbaY0aLSOaejNr0-4Fy4hvqQ4B0syiCY8rFH7hUcDxFs2emWs3LbI_Pl02pPWJAh_RDyf0JCoFCuXQPSR77LKitwn1DuvzdBgIH75efIFtpqF8VLiTwWn_8jZeDOwPQfvjee82W1dMsirAlODrdRc-nH_tw8fexdn5t8pQyh2dOyouFMt1Vkj-VieRgdnuHMLV7ef-9ZrJsA1aqcY6Uki2k1j1fJam2WvZNp6t6xVdMpnaFtPyxBi3Tjq_k8HF2Snq8LR3_Y_0CWQ1_ECzXgOTjXr9dN37dnPSO--jLL7YP6UHiVG9bK0vNKz6Ys__-LUyKXx6qTSjm8-907PLT124xOhT2tiKWyNAriWTh_Dlun-DNk7DlMegZJV0VU2tKqLh26mGRq8mPO3Cef_T2Yfz5LUpHj8nZNHOUNTC6H0IZ-c1kYomjhRNxFxeOaS96A3G0hmdMTCd53nB-4ViXn5-EzH9KIK6sQGX24zEqdsStB_faYLfR4537vTRaG4puq8fsR7f6QCA6xIQiwL4BLQ5zp4rt7JZnF75ltKajlJEMpah5PhOB4xomAw5c82Wf8dsVtz4qNG4j-80e_H6bM7_yMnU_WzjXOpudkR-Zmz0neM7HZzhKJqusZUdH_-uE5yyb6MNn4idkn0n7BeLGko_zd5_SrrhfjJKB2L8t3fNtUwnZ61uC92oYkh4sE0vK8nvlgMrZ9h4EFjWirO30X81pUJOLKoSemhQiGSUOPEOldaiEpJulL8bpaF-lvWXhIInFVtsgWvk__u7j9eSn1exFeXy2mVP3H9ZwZYHP3tLGxEc86_QtkYsNjnlWivZdvGMp13GoLJeppx3Ve2y6jWoqFgd_uLB7fqj6-CUrdZU0jhdD8lBSTWEzOpMI6sFY1JgCgekV5fV9Rz3qEw5DpNWKmMbPGKnA3-f0_Fb9GuYa269oeOjRYbFIO7XGKnvMu9uSjjoUtk7aUZcGWcTxFa1qhLD5RaHfZ0bmjVrLZNP9mmSOO45NRqjN6GwCn0wDuYzqncofY8Z0Mb-zXoNqNbBiW5Te855sYxnklglLQ9S9XguxjLkax-N5bFlHIgaSMo-VPTnEj_8o_8lyeoCABdmKDwmb6W-Vk5BI6dka8rS82U2Ibb6bSrcaTFF9jE0c9y4ij1FWaQB6XYO4fzq5jblQlPlHA4lB8Q6FhakqGiAxMpPUP_8JtK2p3K8gGEhhS2WdMYqLVa4y3dRh0_KscOxDiupC71P1_1AxwbYkFnteEmNQ4dBKAJrKXMXhXkxjvkAqiL4Gl39evElqQHzKPJLfBDdPxZ7-RZ6Lt5BQOjA6dkNT6zMgpiXRmDcuAacL28ITiIourYKusnvDKARQDWZ4rag-aAIsnnHgK6lwunsbJxf0AptPDsxWyX3tAbEYpIcDYjEZ0BnUCM4qNrASAgU6l6W4r98vT67_dbF_4fl1sANDSjhfytYl9hqvGBlkn6sgZ9ylHQcwtkFvbC-1B_716dnJ7cZngsVS67rYOMpxspc6qFMXO7r5XW_d9pD8tROvG7LBRRVLskMkPd7FxFXOWbqh2WPI_tMu1blxS66q5vbw7jiuD039ee2XNL9F585TA4Frj5-XBuRtOVVQ04-9y4v--dRNXFraCV06RDj8E2wTKwNpn48UqFP_0VZTFAA7HbhiEDMWFp11Y4Ge5tv7W--9W7zrYONt266cCTQvKUVxTHZLtzLmS9zjfXbZOt3umrA2vBANPMjNjsbVHp8p4PRdeGo0m5Wt4xszQay-gZnq5tnbGKgx3f6tH_bO8Nev6rz1kntyaYDspdJYyjwW0kdjyvZwO7-S9MB_hKDq_hB9MpHH9ycSgGP_PHp1GC_KTXYP9jQ5lBPDXpfT89uYZuaYGEX2vzi6HU0wxxE1Vm6NlEqwyQU9PE84ITpf4jJf2F1JI3ycz5bCKvJ5VDloZ9k__37-N1PUwowk1hn-6788s1sVnxv81Dbftjt7OGemZy-I5oY41Dgz3PpMHhiK0zIZLjkUaf_sUV9rVVr--A_mw_shM-EauR_YZX3GNWxCaKeBpRN5A0JQNIhX2UBYWFNSQBsP5IE0LKRCbzBgP-GyT7zhTcXZ6dvSj5wXr_kxdhlJRuMxO85ZLyuCrZftFPCUaKY9Z63FNyaLDkU8XizyubRLOI9vj6AEs-vk-I-hej6p1ML4QgmX87ACRxzZLU87hlfSsn4YVQwnPUvpZBjI8udW7kaYResxiTEigHiYOCmUURDzA0jw1qMXVkKDI32VvAhqYgbws-sBuOS062vsFEKL3QtPocZxaGFFA-Su-xXkgrYDhfw9Do506KTrHoDR8wI0g7g0KC4dqa9c5hyoCr54KKpcIBfII3VoJCR_oS2pIU1etyBE0Im_mgDT2PwAJw9c4CRZ4QjgpZ03t5lwXi0bGbUcITntNTKyAG2pKKFcf5Oh-3JlWM2eqcrbZvR6E5HvakpGsqdnmusU4lBIZvjWPw6sc0ILmsFrApcd_eTOMX9Yk3lnfePH0D_pvKOlTOhbGhSe6LIs9Lsm3w9QdCQdHUlSWGE7Aha_AFSrV6TvaRY04zWac2HsS4eMJMB_NY-PdRNUoXE3DQ274UWuTN-DW3vlishUDlIidmCXh-_TanNgd7EPXMuEt0u8Sjh00JJpMbChQy5nZz01Qskaasdu0-2diroGsshrkLj6piofKoehrhvS8sFKC-n_C8MhZ1YjKCsnaojZYpE53cBiYUq5tSUTbFVxo9vdQ45900rz0Wgcj38Ba5gVE7gmA8uB6GPqqFze31VDVWGrDywjg9thXJLBMsAjYcgqrQ3QEYsWCHJCK2uVZd1KpBOpEovCJCZ3MeuwLaxberOY3YiKjKxUorYDh97Dmz51TSOxzPt8tNOavhkrWJ7YRY-MsW-Ker9LoTfqa0ocrfGJVVzQaeM4FixHl7e2jTpW9XY9BU-eMWJ4Zt1jE0luDoq42iJVYqVUOO8VbMZRn8uEzQokQ3BG0g6OWJr4yNSGr88r3wqCkXcp3AYWs2qUNckdL2XqxSUtKt04B_4ZTFbKPGw6uierpXfhkcVYdTBf0c7QkAMgXKuvZkj4_l_1eF1zWFqvcWLP9Us09CSJGJAfzIlHKnvTZ1e7_Ye76P6DZ1eYf4VnKetXuhmrlTTaqPXXuM3yI9_lvTa6fXa6fXa6fXa6fXa6fXa6fXa6fXa6fXa6fXa6fV_odPrpPo5rY39Xlx1ib-49ezGr72m052Dt3t_aOPXys-B_YmdX8MVTa31fzWlBQfv3r42gL02gL02gL02gL02gL02gL02gL02gL02gL02gP03NoBZ2U57wKxsp21gdRq-MTn4V9YqMA5Xv5Zc4PchGFLwWc3dTvGHb2c8J_pZ0V-zljfJM8nvgYbHQrW_ykCKvXXR68MapccfH9soer9h1vUxjXLjzw5tlPvuN0-5_N2gjbIP1mWvDtos-THBf10XvLJQ_nGkJwSHhyq5f1uXy79I-9hsy4_xN073_QY9PDXdVclqOt5N5f7wm_eOPpIKD4hU5O7bdZmr03hS4qAmscHf0oebLaD8wmmjUncbnO1JudQB2rjuBv9am8STIusLb3Ct9OFGabGvs_ZMIrPBpZ6UWbYTbdZlg0OtjmoUzcenm-U2ONSzLL8md81Ndxsc6rl-uvfofBs8qmkqT0leddS9Bq96rqfubbDYvQa_WpvIkyJrFrvX5FJPSUuKUat6_dev_wtRrGqpsmAAAA) · [Worked check](#check-the-result)

## Try it in the editor

**Before running** A full run requests an image edit even if the first attempt passes. [The rating is a separate result](../docs/check-a-revision.md).

1. Find **Material brief** on the canvas or use the magnifier beside its name in **Outline**. Describe one surface whose features have clear heights and finishes - a raised knot, a recessed crack, a patch worn smooth - so the channels have something definite to agree or disagree about.
2. This workflow has 12 model steps. Check the estimate and the inputs before you choose **Run**. Generating results can spend NanoGPT balance.
3. Read the final map audit against the corrected sheet: every feature at the same position in all four quadrants, the normal and height channels agreeing on its height, the roughness channel matching its finish, and every channel pure.

The maps are drawn by an image editor, not computed from geometry, and the surveyor reads their brightness and tints by eye - a normal map with the right colours but scrambled slope directions would pass while shading wrongly in a renderer.

## Check the result

Live-proven 2026-12-18: round 1 audited MAPS AGREE (5 of 5 features kept in every channel, heights and finishes agreeing, channels pure), but the re-audit of the polished sheet convicted the moss groove - BUMP in the normal map, DARK in height - HEIGHT DISAGREES. [Run notes](../graphs/material-maps.NOTE.txt#L2)

Pick one feature and follow it around the four quadrants: same position in each, bright or dark in height as its depth demands, bumped or dented in the normal map to match, and bright in roughness only if its finish is rough.

## Inputs

An ellipsis marks a shortened sample. In **Outline**, expand the input and choose **Read text** for the full prompt.

| Input | Sample or file | Command-line key |
| --- | --- | --- |
| Material brief | A weathered oak plank surface seen flat from directly above, filling the whole square frame: warm mid-brown… | `scene.text` |
| Ask for the survey | Write the map survey for this picture. | `ask.text` |

<details>
<summary>Wiring diagram</summary>

Read down the page. **From** lists the steps that supply each box. The arrow names its output.

![Diagram of 17 steps. The next table lists the same connections.](maps/material-maps.svg)

</details>

<details>
<summary>How the 17 steps connect</summary>

In **Outline**, expand a name to see its connections. Follow a name under **Receives from** to find the source. **Join text** takes the inputs in the order shown. Its separator can include instructions.

| Step | Action | Receives from |
| --- | --- | --- |
| 1. Material brief | Supply text | — |
| 2. Ask for the survey | Supply text | — |
| 3. Material card - GLM cards the surface | Write a response | Material brief |
| 4. Texture prompt - GLM briefs by the card | Write a response | Material card - GLM cards the surface |
| 5. Sheet instruction - GLM directs by the card | Write a response | Material card - GLM cards the surface |
| 6. Paint the basecolor - Muse | Make a picture | Texture prompt - GLM briefs by the card |
| 7. Split into maps - Muse Edit builds the sheet | Edit a picture | Sheet instruction - GLM directs by the card<br>Paint the basecolor - Muse |
| 8. Map survey - Gemini reads the sheet, blind | Write a response | Ask for the survey<br>Split into maps - Muse Edit builds the sheet |
| 9. Join Material card + map survey | Join text | Material card - GLM cards the surface<br>Map survey - Gemini reads the sheet, blind |
| 10. Map audit - GLM scores the channels against each other | Write a response | Join Material card + map survey |
| 11. Join Card + survey + audit | Join text | Join Material card + map survey<br>Map audit - GLM scores the channels against each other |
| 12. Maps agree - audited | Choose a label | Join Card + survey + audit |
| 13. Repair instruction - GLM names what the channels lost | Write a response | Join Card + survey + audit |
| 14. Repair the sheet - Muse Edit fixes the maps | Edit a picture | Repair instruction - GLM names what the channels lost<br>Split into maps - Muse Edit builds the sheet |
| 15. Corrected survey - Gemini reads the repaired sheet, blind | Write a response | Ask for the survey<br>Repair the sheet - Muse Edit fixes the maps |
| 16. Join Material card + corrected survey | Join text | Material card - GLM cards the surface<br>Corrected survey - Gemini reads the repaired sheet, blind |
| 17. Map re-audit - GLM re-scores the corrected sheet | Write a response | Join Material card + corrected survey |

</details>

<details>
<summary>Which models run</summary>

Independent branches can run together. A model’s review can miss mistakes.

| Step | Model |
| --- | --- |
| 3. Material card - GLM cards the surface | `z-ai/glm-5.3-flash` |
| 4. Texture prompt - GLM briefs by the card | `z-ai/glm-5.3-flash` |
| 5. Sheet instruction - GLM directs by the card | `z-ai/glm-5.3-flash` |
| 6. Paint the basecolor - Muse | `meta/muse-image/text-to-image` |
| 7. Split into maps - Muse Edit builds the sheet | `meta/muse-image/edit` |
| 8. Map survey - Gemini reads the sheet, blind | `google/gemini-3.8-flash` |
| 10. Map audit - GLM scores the channels against each other | `z-ai/glm-5.3-flash` |
| 12. Maps agree - audited | `perplexity/pplx-decider-v1.2` |
| 13. Repair instruction - GLM names what the channels lost | `z-ai/glm-5.3-flash` |
| 14. Repair the sheet - Muse Edit fixes the maps | `meta/muse-image/edit` |
| 15. Corrected survey - Gemini reads the repaired sheet, blind | `google/gemini-3.8-flash` |
| 17. Map re-audit - GLM re-scores the corrected sheet | `z-ai/glm-5.3-flash` |

</details>

<details>
<summary>Test the steps without a model</summary>

This [Python test](../test/validate_material_maps.py) sends prepared replies through the workflow and checks which requests each step makes. A real result still needs your review.

Follow the [setup instructions](../CONTRIBUTING.md#offline-checks), then run this command from the repository root.

```sh
python3 test/validate_material_maps.py
```

</details>

## Use the terminal

[Install one CLI](README.md#current-runners) and work from the repository root. Inspect the graph offline without a key using either command.

```sh
npx nanoodle inspect graphs/material-maps.noodle-graph.json
```

```sh
nanoodle-py inspect graphs/material-maps.noodle-graph.json
```

Check that `npx nanoodle --help` or `nanoodle-py run --help` lists `--save-step`. If it’s missing, [install the current runner](README.md#current-runners). This option saves earlier results without repeating the model calls.

Generating results sends the relevant inputs to the provider and **spends balance**. Set `NANOGPT_API_KEY` in your environment.

<details>
<summary>Try the edit from step 1 in the terminal</summary>

Copy the full text below into the named file. Describe one surface whose features have clear heights and finishes - a raised knot, a recessed crack, a patch worn smooth - so the channels have something definite to agree or disagree about.

**Material brief** → `input.txt`

~~~text
A weathered oak plank surface seen flat from directly above, filling the whole square frame: warm mid-brown wood with long horizontal grain. Near the upper right, one raised knot standing proud of the surface. Along the lower left, one deep open crack recessed into the wood. In the centre, one pale patch worn completely smooth and level by years of feet. Along the top edge, rough splintered grain, raised and jagged. Along the bottom edge, a recessed groove filled with dark green moss, soft and rough. Colour and pattern of the surface only.
~~~

Add this option before `--out` in one command below.

`--input scene.text=@input.txt`

</details>

Run **one** command.

**JavaScript**

```sh
npx nanoodle run graphs/material-maps.noodle-graph.json \
  --save-step director --save-step paint \
  --save-step carve --save-step checker \
  --save-step fix \
  --out ./out
```

**Python**

```sh
nanoodle-py run graphs/material-maps.noodle-graph.json \
  --save-step director --save-step paint \
  --save-step carve --save-step checker \
  --save-step fix \
  --out ./out
```

### Find your results

Open `./out` and match the start of each filename to the step below. The terminal shows the file paths and final text. To keep these files next time, change `--out ./out` to `--out ./second`.

| Step | Where to look |
| --- | --- |
| 3. Material card - GLM cards the surface | Text · `step-director.txt` |
| 6. Paint the basecolor - Muse | Picture · `step-paint` |
| 7. Split into maps - Muse Edit builds the sheet | Picture · `step-carve` |
| 10. Map audit - GLM scores the channels against each other | Text · `step-checker.txt` |
| 12. Maps agree - audited | Read in the terminal |
| 14. Repair the sheet - Muse Edit fixes the maps | Picture · `step-fix` |
| 17. Map re-audit - GLM re-scores the corrected sheet | Read in the terminal |

[All workflows](../README.md) · [All recipes](README.md) · [Command guide](https://nanoodle.com/guide/run-headless)
