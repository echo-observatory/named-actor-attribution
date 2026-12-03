# named-actor-attribution

A small, frozen English eval dataset for one task: finding the text segments that express what a named actor said, wrote, believes or intends, and attributing each one to that actor.
Its items are graded into 8 difficulty tiers, so that an eval shows where a system starts to fail, not only how well it does overall.

It is the task of Karaage's attribution step, and the [`evals`](https://github.com/echo-observatory/evals) repo scores Karaage against it.

**Version 1.1.0:** 372 items and 497 gold segments, in [`items.jsonl`](items.jsonl). The texts are CC BY; the annotations are CC BY 4.0.

**To see what it holds, read [`dev.md`](dev.md):** the 75 items of the dev split, by tier, with the text attributed to each actor highlighted.

## Files

| Path | What it holds |
| --- | --- |
| [`items.jsonl`](items.jsonl) | The dataset: one item per line. |
| [`tiers.md`](tiers.md) | The tiers: what each one asks for, its counts per split, and how far two humans agree on it. |
| [`dev.md`](dev.md) | The dev items, readable, by tier, with five prototypes per tier marked. The test items aren't shown. |
| [`CHANGELOG.md`](CHANGELOG.md) | The versions of the dataset. |
| [`docs/specification.md`](docs/specification.md) | The definition of the dataset: task, difficulty levels and tiers, format, scoring, splits and versions. |
| [`docs/guidelines.md`](docs/guidelines.md) | The annotation guidelines, with the decisions taken on hard cases: what counts as a segment, where it ends, how speakers are named. |
| [`docs/evaluation.md`](docs/evaluation.md) | Scoring a system against the gold. |
| [`docs/releasing.md`](docs/releasing.md) | Publishing a new version. |
| [`build/`](build/) | How the dataset was built: the annotated documents, the cut lists, the prompts, the annotation page and the agreement record. |
| [`src/named_actor_attribution/`](src/named_actor_attribution/), [`tests/`](tests/) | The `naa` command line: the evaluator, and the tools that build the dataset. |

## The task

A system reads the plain text of an item and returns non-overlapping character ranges, each attributed to one named person or organization by its canonical name: the fullest name the item gives, without titles. Text outside these ranges is not attributed to anyone named, which covers narration, the author's voice, unnamed sources and documents. The full definition is in the [specification](docs/specification.md), §2; "spec §N" below refers to its sections.

## Format

An item (spec §6), here a short dev item of tier T4:

```json
{
  "item_id": "wikinews-quote-rich-100-38-05",
  "tier": "T4",
  "tier_breaks": ["D"],
  "split": "dev",
  "text": "\"I’ve written off Google’s competition as a threat to Google’s long-term market share gains,\" said Jordan Rohan of RBC Capital Markets. \"But I haven’t written off Google’s own ability to stretch too far and try to do too much. Ultimately, that is the biggest risk in the Google story.\"",
  "word_count": 49,
  "source": {"url": "https://en.wikinews.org/wiki/Google_to_invest_in_alternative_energy", "title": "Google to invest in alternative energy", "date": "2007-11-28", "publisher": "Wikinews", "license": "CC BY 2.5", "attribution_line": "“Google to invest in alternative energy”, by Wikinews contributors (2007-11-28), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Google_to_invest_in_alternative_energy. Converted to plain text.", "document": "wikinews-quote-rich-100-38", "start_offset": 1479, "adapted": false, "adaptation": null},
  "speakers": [{"speaker_id": "S1", "canonical_name": "Jordan Rohan", "type": "person"}],
  "segments": [
    {"segment_id": "G1", "speaker_id": "S1", "start": 1, "end": 91, "text": "I’ve written off Google’s competition as a threat to Google’s long-term market share gains", "detection_level": "D1", "reference_level": "R1"},
    {"segment_id": "G2", "speaker_id": "S1", "start": 137, "end": 284, "text": "But I haven’t written off Google’s own ability to stretch too far and try to do too much. Ultimately, that is the biggest risk in the Google story.", "detection_level": "D3", "reference_level": "R1"}
  ],
  "distractors": [],
  "annotation": {"drafted_by": "claude-opus-5-5", "miss_check_by": "deepseek/deepseek-v4-pro-0813", "reviewed_by": "Mathieu", "second_annotator": null, "nested_checked": true, "notes": ""}
}
```

- **Offsets** are in Unicode code points, 0-based, end excluded, into `text` as stored. Paragraphs are separated by a blank line.
- **`segments`** are the gold, with the detection (D1–D5) and reference (R1–R6) levels that set the item's `tier` (spec §3, §4). `tier_breaks` says which caps of the tier below the item breaks.
- **`distractors`** mark text that a careless system might attribute to a named actor, by type, such as `unnamed_source` (spec §5.3). They are not exhaustive, and only serve to break down errors.
- **`source`** gives the licence and the credit line to reuse the text with.

A system's output for that item, one line per item:

```json
{"item_id": "wikinews-quote-rich-100-38-05", "segments": [{"start": 1, "end": 91, "speaker": "Jordan Rohan"}, {"start": 137, "end": 284, "speaker": "Jordan Rohan"}]}
```

## Scoring

Requires Python 3.12 or later and [uv](https://docs.astral.sh/uv/). The evaluator has no dependencies beyond the standard library.

```bash
uv sync
uv run naa evaluate items.jsonl predictions.jsonl --split test --out metrics.csv
```

The headline is joint F1 and joint precision per tier: a gold segment counts as found only with the right speaker (spec §8). Score the test split in aggregate only, and look into errors on dev; compare scores within one version of the dataset. [`docs/evaluation.md`](docs/evaluation.md) has the details, and the use from Python.

## Dataset card

### What it holds

372 items in 8 difficulty tiers, with 497 gold segments and 194 distractors: short passages of English news and blog roundups published between 2005 and 2025. [`tiers.md`](tiers.md) gives the counts per tier and split.

- **Splits:** 75 items in dev, 297 in test. Dev is free to use. Test is scored in aggregate only, and never inspected item by item (spec §9). Documents were drawn at random, and all the items of a document are in one split; [`build/splits.json`](build/splits.json) has the seed.
- **Sources and licences:** Global Voices, 156 items, CC BY 3.0; Wikinews, 216 items, CC BY 2.5 or 4.0. Each item has its licence, URL and credit line (`source`), and [`build/annotations/README.md`](build/annotations/README.md) credits every document. 27 items are adapted: they say so, with the edit.

### How it was made

The building is in [`build/`](build/), with its record and tools.

1. **Drafted** by Claude Opus 5.5: segments, speakers, distractors, levels, and the choice of passages ([`build/prompts/drafting.md`](build/prompts/drafting.md)).
2. **Miss-checked** by DeepSeek V4 Pro, which flags what a draft may have missed.
3. **Reviewed** by one person, item by item: everything but the levels.
4. **Compared** with a second annotator, who labelled 80 items from plain text ([`build/agreement/`](build/agreement/)). Speaker accuracy was at least 0.90 in every tier. The gold was then corrected, and 24 items were dropped.

### Known limits

- **Cleaner than real text.** Ambiguous passages are left out on purpose, with joint attributions ("Berg and Holm said…"), nested ones ("A said that B told her…") and non-English text. Some low-tier items are adapted.
- **One canonical name per speaker and item.** Reconciling actors across documents is out of scope.
- **The gold may share its drafter's blind spots.** Reports should flag the scores of Claude-based systems. The reviewer corrected drafts rather than labelling from scratch, and the miss check flagged no real miss.
- **T5 and T0 are the least settled tiers.** T5 had the lowest agreement (joint F1 0.76), and the second annotator marked text in half of the T0 items. The agreement samples are small.
- **T6 measures two things:** references across a paragraph break, mostly, and competing candidates.
- **T7 measures detection, not reference.** All its items are there for a segment that crosses a paragraph or has no cue nearby, and 34 of its 47 segments name the speaker in the same sentence or in the lead-in. No segment is R6 (a speaker with no mention), and only 5 are R4 (a role or descriptor).
- **The order of the tiers is by rule, and untested.** Nothing yet shows that systems find T7 harder than T6.
- **Thin margins.** T7 test has exactly the 40 segments of the target, and T5, T6 and T7 dev have 5 items each.
- **Narrow sources.** Two publishers, and 80 test items from a corpus on Iran's nuclear programme. These are test-only, to keep another evaluation blind.
- **Public text.** The articles are on the web, so systems may have seen them in training, though not the labels.

## Tests

```bash
uv run pytest
```

The tests of the annotation page run its self-test in headless Chrome or Chromium, and are skipped when neither is found. Set `CHROME` to the browser's path if it isn't found on its own.

## Licence

The annotations, the documentation and the code are under [CC BY 4.0](LICENSE). The texts keep their own licences: CC BY 3.0 for Global Voices, and CC BY 2.5 or 4.0 for Wikinews. Reusing an item means crediting its text too: its licence and its credit line are in `source`.
