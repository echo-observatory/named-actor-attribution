# Releasing a version

How a new version of the dataset is published, once its items are built and reviewed in [`build/`](../build/). Commands run from the repo root.

## When

Any change to the items, the gold or the evaluator makes a new version, logged in the [CHANGELOG](../CHANGELOG.md): scores are only compared within one version (spec §9). A change to the documentation or to the build tools alone doesn't.

## Steps

1. **Build the items** from the cut lists, with the splits and the agreement sample:

   ```bash
   uv run naa cut build/cuts/*.json --splits build/splits.json --agreement build/agreement/sample.json \
     --corpus ../obs-test-datasets/global-voices-cheese-181/articles.jsonl \
     --corpus ../obs-test-datasets/wikinews-quote-rich-100/articles.jsonl \
     --corpus ../obs-test-datasets/wikinews-repeated-claims-iran-nuclear-59/articles.jsonl \
     --out items.jsonl
   ```

   It prints the yield table: items and segments per tier and split, against the minimums of spec §9.

2. **Validate** them: `naa validate` runs the acceptance checks of spec §10, and exits with 1 if any fails.

   ```bash
   uv run naa validate items.jsonl
   ```

   Two checks need people, and are done in the item review: that no item holds a nested or joint attribution (the script only checks that `nested_checked` is set), and that no speaker's name forms conflict within an item.

3. **Write [`dev.md`](../dev.md)**, the readable dev items, if items changed. It marks the prototypes, five dev items per tier, whose ids are in [`build/prototypes.json`](../build/prototypes.json).

   ```bash
   uv run naa dev-items items.jsonl
   ```

4. **Update the documentation:** the counts in [`tiers.md`](../tiers.md) and in the dataset card of the [README](../README.md), the card's known limits, a CHANGELOG entry, and the version in `pyproject.toml`.

5. **Tag and publish**, once the PR is merged: an annotated tag `vX.Y.Z` on `main`, and a GitHub release with the same title, saying what changed and that scores are compared within one version only.

## Keep in place

The `evals` repo reads `items.jsonl` at the root and the package in `src/named_actor_attribution/` at a version's tag. Moving either breaks its reading of later versions.
