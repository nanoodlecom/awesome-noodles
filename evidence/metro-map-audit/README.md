# Which train goes to Reef?

Open [Find a route on a transit map](../../recipes/metro-map-audit.md). Upload [Ternhaven](ternhaven.png) in **Transit map**, leave **Trip** at `Bell to Reef` and run it. Can you get there with just one change?

![Ternhaven. The red and green lines cross between Clock and Market. The double rings are at Market and Cove.](ternhaven.png)

The green line passes straight over the red. A double ring marks a change, so you need the blue train for one stop. Here’s the saved answer.

```text
Line A toward Beach | Bell → Gull → Clock → Market
Line B toward Spire | Market → Cove
Line C toward Reef | Cove → Hill → Reef
6 stops · 2 transfers
```

**Try a different map.** Upload [Night Orchard](night-orchard.png) and set **Trip** to `Mill to Gate`. The planner prioritizes fewer transfers and breaks ties by stop count. Changing at Forum and Pond takes four stops. Changing just once at Oak adds two stops.

```text
Line 1 toward Pine | Mill → Forum → Oak
Line 2 toward Gate | Oak → Cedar → Rise → Pond → Gate
6 stops · 1 transfer
```

**Check a missing station.** On Ternhaven, `Cove to Elm` returned “Unsure — Elm is not listed in the station index.”

## What changed

On 26 December 2026 we compared four versions on Ternhaven, then tried the two Tencent versions on Night Orchard for the first time. Each row is one live run. The [single-call prompts and settings](direct-prompts.json) use the same map and trip as the [two-step graph](../../graphs/metro-map-audit.noodle-graph.json). Prices are runner-reported USD, rounded to eight decimals.

| Trip | Version | Correct legs | Stops | Transfers | USD |
| --- | --- | ---: | ---: | ---: | ---: |
| Bell to Reef | Mistral, basic prompt | 3/3 | 6 | 2 | 0.00050046 |
| Bell to Reef | Mistral, explicit crossing and direction rules | 3/3 | 6 | 2 | 0.00051479 |
| Bell to Reef | Tencent, same rules | 3/3 | 6 | 2 | 0.00029014 |
| Bell to Reef | Tencent, index then route | 3/3 | 6 | 2 | 0.00042264 |
| Mill to Gate | Tencent, direct | 2/2 | 6 | 1 | 0.00020628 |
| Mill to Gate | Tencent, index then route | 2/2 | 6 | 1 | 0.00044734 |
| Cove to Elm | Tencent, index then route | Withheld | — | — | 0.00024290 |

Direct `tencent/hy4.1-flash` was cheapest. It tied `mistralai/mistral-5-flash` on the first route. We kept the extra map-reading step so you can check the whole line, including a terminal you never visit. On the two successful trips the index matched all 31 station entries in order and all five interchanges. The second call sees only the index and your trip.

Both practice maps are original and fictional. For your own map, use a clear crop of a few two-way lines, keeping the legend and terminals. A model can miss a station or misread a junction. These runs tell us little about dense or branching networks. Check actual service and accessibility with the operator.

## Reproduce the checks

Run `python3 evidence/metro-map-audit/score.py` from the repository root to check the [saved answers](trips.json) offline. The [scorer](score.py) searches the hand-written line lists for the minimum transfers and stops, then checks every leg, direction, interchange and total. It also checks the saved station indexes and the response to the missing destination.

For new provider runs with a configured key, save the index alongside the route.

```sh
nanoodle-py run graphs/metro-map-audit.noodle-graph.json \
  --input map.image=@evidence/metro-map-audit/ternhaven.png \
  --save-step look --out ./ternhaven

nanoodle-py run graphs/metro-map-audit.noodle-graph.json \
  --input map.image=@evidence/metro-map-audit/night-orchard.png \
  --input 'brief.text=Mill to Gate' --save-step look --out ./night-orchard
```
