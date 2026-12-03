# Evaluating a system

`naa evaluate` scores a system's output against the gold, by the rules of spec §8.

```bash
uv sync
uv run naa evaluate items.jsonl predictions.jsonl --split test --out metrics.csv
```

- `items.jsonl`: the gold.
- `predictions.jsonl`: one JSON object per item, in the system-output format of spec §6. An item without a prediction is scored as an empty one.
- `--split` scores one split; `--only` scores the ids listed in a JSON file with an `items` list.

It prints, and with `--out` writes as CSV, one row per tier: joint precision, recall and F1 (the headline), detection precision, recall and F1, and speaker accuracy. It also prints T0 false positives, the rate of invalid outputs, recall and speaker accuracy by level, and the distractors hit by type. A score with nothing to measure, such as precision without predictions, is left empty.

## Rules of use

- **Test is scored in aggregate only**, never inspected item by item. Look into errors on dev (spec §9).
- **Compare scores within one version** of the dataset: any change to the items, the gold or the evaluator makes a new version ([CHANGELOG](../CHANGELOG.md)).
- **Systems based on Claude may be favoured**: the gold was drafted by Claude Opus 5.5, and may share its blind spots (spec §7).

## Speaker names

A predicted speaker is right if it equals the gold speaker's canonical name once both are normalized: lowercased, spaces collapsed, without a leading "the", and without the titles, roles and degrees listed in [`evaluate.py`](../src/named_actor_attribution/evaluate.py). Any other form, such as a short name, is wrong (spec §8.1).

## From Python

The evaluator has no dependencies beyond the standard library. `named_actor_attribution.evaluate` gives:

- `normalize_speaker(name)`: a name as the evaluator compares it;
- `score(items, predictions)`: one score per item, with `predictions` keyed by item id;
- `by_tier(scores)`, `slices(scores)`, `distractor_hits(scores)`: the pooled figures that `naa evaluate` prints.

The `evals` repo reads `items.jsonl` and `src/named_actor_attribution/` at a version's tag, so that the gold and its scoring rules always go together.
