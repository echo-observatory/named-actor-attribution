# Building the dataset

How the items of [`items.jsonl`](../items.jsonl) were made, with the record of that work and the tools to build the next version. Publishing a version is in [`docs/releasing.md`](../docs/releasing.md).

## Steps

1. **Annotate whole source documents** in the [markup format](markup.md): Claude drafts them, and a DeepSeek model on OpenRouter looks for missed segments ([drafting](drafting.md), spec §7).
2. **Cut items** from the documents by computed tier, adapting low-tier passages where needed ([cutting](cutting.md), spec §5.1).
3. **Review the items** in the annotation page. Corrections go back into the documents, which stay the record.
4. **Compare with a second annotator** on a sample of the items, and adjudicate ([`agreement/`](agreement/), spec §7).
5. **Release** a version ([`docs/releasing.md`](../docs/releasing.md)).

## Contents

| Path | What it holds |
| --- | --- |
| [`annotations/`](annotations/) | The annotated source documents, one file each, with their licence and credits. |
| [`cuts/`](cuts/) | The cut lists: the passages kept as items, their reviews, and the items dropped, with the reason. |
| [`splits.json`](splits.json) | The split, dev or test, of each source document, with the seed and procedure that drew it (spec §9). |
| [`agreement/`](agreement/) | The agreement sample, the codebook given to the second annotator, their labels and the results. |
| [`prototypes.json`](prototypes.json) | The ids of the prototypes, five dev items per tier, from which `prototypes.md` is written. |
| [`prompts/`](prompts/) | The models used for drafting, and the miss-check prompt. |
| [`annotator/annotator.html`](annotator/annotator.html) | The annotation page: a single HTML file with no dependencies. |
| [`markup.md`](markup.md), [`drafting.md`](drafting.md), [`cutting.md`](cutting.md) | The markup format, how documents are drafted and miss-checked, and how items are cut and reviewed. |

The rules annotators follow are in [`docs/guidelines.md`](../docs/guidelines.md).

## Sources

Corpora of English texts whose licence allows redistribution, from `obs-test-datasets`, cloned next to this repo:

- [`global-voices-cheese-181`](https://github.com/echo-observatory/obs-test-datasets/tree/main/global-voices-cheese-181) (CC BY 3.0): mostly blog roundups, rich in block quotes and tweets, so it suits the higher tiers;
- [`wikinews-quote-rich-100`](https://github.com/echo-observatory/obs-test-datasets/tree/main/wikinews-quote-rich-100) (CC BY 2.5 or 4.0): news articles chosen for their quotes, mostly inline ("…,” said X), with several named speakers per article. Not `wikinews-piracy-30`, which is Karaage's development set.
- [`wikinews-repeated-claims-iran-nuclear-59`](https://github.com/echo-observatory/obs-test-datasets/tree/main/wikinews-repeated-claims-iran-nuclear-59) (CC BY 2.5 or 4.0): short news items on Iran's nuclear programme, with many officials and governments as speakers. Its items go to the `test` split only, since that set is meant to stay blind for repeated-claims evaluation.

No Retriever data: the dataset is meant to be published.

## Setup

From the repo root, as for scoring: `uv sync`. The miss check needs an OpenRouter key, `NAA_API_KEY`, in the environment or in the repo's `.env`. Commands run from the repo root, and their default paths point into `build/`.

## Commands

```bash
# Create blank documents from a corpus, ready to annotate (writes build/annotations/<source>-<id>.xml)
uv run naa new ../obs-test-datasets/global-voices-cheese-181/articles.jsonl 483946 766250

# Annotate a document from a draft that quotes each span (drafting.md)
uv run naa apply build/annotations/global-voices-cheese-181-483946.xml draft.json

# Ask a second model for missed segments and doubts (drafting.md)
uv run naa misscheck build/annotations/global-voices-cheese-181-483946.xml

# Check documents: exits 1 if any has an error
uv run naa check build/annotations/*.xml

# Accept a deliberate change to a document's text
uv run naa rehash build/annotations/global-voices-cheese-181-483946.xml

# Create an adapted passage, as a document of its own (cutting.md)
uv run naa adapt adaptation.json

# List documents' paragraphs, to choose the passages to cut
uv run naa runs build/annotations/*.xml

# Build the items from the cut lists, check them, report their tiers, and build a page to review them
uv run naa cut build/cuts/*.json --corpus ../obs-test-datasets/global-voices-cheese-181/articles.jsonl \
  --corpus ../obs-test-datasets/wikinews-quote-rich-100/articles.jsonl \
  --corpus ../obs-test-datasets/wikinews-repeated-claims-iran-nuclear-59/articles.jsonl --out items.jsonl --page items.html

# Record the review of items saved from that page; corrections go back into their documents
uv run naa review reviewed-items.xml

# Assign source documents to dev or test at random, meeting the per-tier minimums of spec §9
uv run naa assign-splits build/cuts/*.json

# Draw the agreement sample, 20% of each tier, and build a blank page of its items for a second annotator
uv run naa agreement build/cuts/*.json --page agreement-blank.html

# Build a copy of the annotation page with documents built in, to send to an annotator;
# --blank removes the annotation, for annotating from scratch
uv run naa page build/annotations/a.xml build/annotations/b.xml --out to-send.html --blank

# Split a file saved with the page's "Save all" into one file per document
uv run naa split annotations-2026-11-20.xml --out second-annotator/
```

Pages and saved reviews are scratch files: keep them in `temp/`, which git ignores.

## Annotation page

[`annotator/annotator.html`](annotator/annotator.html) opens in any browser, offline. Nothing leaves the page: it reads and writes files on your computer.

- **Open** one or more markup files with Open…, or drop them on the page. In Chrome and Edge, Save writes back to the file you opened; in other browsers, it downloads the file.
- **Read:** segments are coloured by speaker, with the speaker's name before each and the levels after; distractors are dashed, exclusions hatched. Labels can be hidden. The Checks panel lists the problems `naa check` would report; click one to go to its span.
- **Edit:**
  - select text, then pick a speaker in the toolbar (or press `1`–`9`) to make it a segment, or make it a distractor or an exclusion. Selections snap to whole words and drop surrounding quotation marks; hold Alt while selecting for exact characters;
  - click a span to change its speaker, kind, levels, note or boundaries (◀ ▶ move an edge by a word, with Shift by a character), or delete it;
  - in Speakers: rename, change the type, merge a speaker into another, or add one. "Use … as speaker" in the toolbar adds a speaker named after the selected text;
  - set the document's status and your name in the header. Undo with Ctrl+Z.
- **Unsaved work** is kept in the browser while you work, and offered back when the same document is opened again.
- **Annotators** get a copy built with `naa page`, with the documents inside it. Several documents open as a list. "Save all" writes each document back to the file it was opened from, where the browser allows it (Chrome and Edge); documents built into the page, or opened in other browsers, are downloaded together as one file, to split with `naa split`.

## Agreement between two annotators

`naa evaluate` also scores a file saved from the annotation page against the gold, which gives the agreement of spec §7:

```bash
uv run naa evaluate items.jsonl second-annotator.xml --only build/agreement/sample.json
```

It refuses an item whose text has changed since it was annotated. Report the agreement from the second annotator's first pass, before any adjudication: correcting the gold with their labels, then scoring it against them, would overstate it.
