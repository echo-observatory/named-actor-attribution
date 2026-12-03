"""`dev.md`: the dev items in readable Markdown, by tier, with the prototypes marked (spec §4, §9).

Written for GitHub, which keeps <mark>, <ins>, <b>, <i>, <sub> and title attributes, and strips styles:
the speakers of an item are told apart by highlight styles rather than colours, each span has a tooltip,
and a legend follows the text. The test split is left out: it is never inspected item by item (spec §9).
"""

from __future__ import annotations

import html
import re

from . import items as items_mod

# Spec §4: name and main added difficulty of each tier.
TIER_NAMES = {
    "T0": ("Distractors only", "False positives: no gold segment at all"),
    "T1": ("Explicit direct", "Baseline"),
    "T2": ("Explicit indirect", "Paraphrase and mixed speech; short name forms"),
    "T3": ("Several named speakers", "Telling explicit speakers apart"),
    "T4": ("Local coreference", "Pronouns; cue-less continuation segments"),
    "T5": ("Beliefs and descriptors", "Private states, non-verbal cues; role descriptors"),
    "T6": ("Ambiguous or distant reference", "Competing compatible candidates; distant antecedents"),
    "T7": ("Implicit and discontinuous", "No-mention speakers; distant cues; segments crossing paragraphs"),
}
# One highlight style per speaker of an item, in the order of its speakers: opening, closing, name in the legend.
STYLES = [("<mark{t}>", "</mark>", "highlighted"),
          ("<mark{t}><ins>", "</ins></mark>", "highlighted and underlined"),
          ("<mark{t}><b>", "</b></mark>", "highlighted and bold"),
          ("<mark{t}><ins><b>", "</b></ins></mark>", "highlighted, underlined and bold")]
DISTRACTOR = ("<i{t}>", "</i>")


class DevItemsError(ValueError):
    """The prototypes don't fit spec §4, or an item has more speakers than there are styles."""


def _escape(text: str) -> str:
    """Text as Markdown shows it as is: HTML and Markdown's inline syntax escaped."""
    return re.sub(r"([\\`*_\[\]|~])", r"\\\1", html.escape(text, quote=False))


def _caps(tier: str) -> str:
    _, d, r, speakers, words = next(t for t in items_mod.TIERS if t[0] == tier)
    who = "no speaker" if speakers == 0 else "any number of speakers" if speakers is None else \
        "1 speaker" if speakers == 1 else f"up to {speakers} speakers"
    return ", ".join([x for x in (d, r) if x] + [who, f"up to {words} words"])


def _text(item: dict) -> list[str]:
    """The item's text as quoted paragraphs, its segments highlighted and its distractors in italics."""
    text = item["text"]
    style = {s["speaker_id"]: STYLES[k] for k, s in enumerate(item["speakers"])}
    names = {s["speaker_id"]: s["canonical_name"] for s in item["speakers"]}
    spans = [(s["start"], s["end"], style[s["speaker_id"]],
              f"{names[s['speaker_id']]} ({s['detection_level']}, {s['reference_level']})") for s in item["segments"]]
    spans += [(a, b, DISTRACTOR, f"distractor: {d['type']}") for d in item["distractors"] for a, b in d["spans"]]
    pieces, pos = [], 0
    for start, end, st, tip in sorted(spans, key=lambda s: s[0]):
        pieces += [(None, text[pos:start], None), (st, text[start:end], tip)]
        pos = end
    pieces.append((None, text[pos:], None))

    paragraphs, current = [], ""
    for st, chunk, tip in pieces:
        for k, part in enumerate(chunk.split("\n\n")):  # a span across paragraphs is styled in each
            if k:
                paragraphs.append(current)
                current = ""
            if part:
                body = _escape(part).replace("\n", "<br>")
                if st:
                    title = ' title="' + html.escape(tip) + '"'
                    body = st[0].format(t=title) + body + st[1]
                current += body
    paragraphs.append(current)
    lines = []
    for p in paragraphs:  # a paragraph that would start a heading, a quote or a list
        lines += ["> " + re.sub(r"^(#|>|[-+] |\d+[.)] )", r"\\\1", p), ">"]
    return lines[:-1]


def _legend(item: dict) -> str:
    parts = [f"{o.format(t='')}{label}{c}: {_escape(s['canonical_name'])} ({s['type']})"
             for (o, c, label), s in zip(STYLES, item["speakers"])]
    types = sorted({d["type"] for d in item["distractors"]})
    if types:
        parts.append(f"<i>italics</i>: distractor ({', '.join(types)})")
    return " · ".join(parts + [f"{item['word_count']} words"])


def render(all_items: list[dict], prototypes: dict[str, list[str]]) -> str:
    """dev.md, from the items and the ids of the prototypes by tier (5 dev items each, spec §4)."""
    by_id = {i["item_id"]: i for i in all_items}
    for tier in TIER_NAMES:
        ids = prototypes.get(tier, [])
        wrong = [k for k in ids if k not in by_id or by_id[k]["tier"] != tier or by_id[k]["split"] != "dev"]
        if len(ids) != 5 or wrong:
            raise DevItemsError(f"{tier} needs 5 dev prototypes; has {len(ids)}"
                                + (f", of which not dev {tier}: {', '.join(wrong)}" if wrong else ""))
    marked = {k for ids in prototypes.values() for k in ids}
    dev = [i for i in all_items if i["split"] == "dev"]
    crowded = [i["item_id"] for i in dev if len(i["speakers"]) > len(STYLES)]
    if crowded:
        raise DevItemsError(f"more than {len(STYLES)} speakers, more than there are highlight styles: {', '.join(crowded)}")
    by_tier = {t: sorted((i for i in dev if i["tier"] == t), key=lambda i: i["item_id"]) for t in TIER_NAMES}

    out = ["# Dev items", "",
           f"The {len(dev)} items of the `dev` split, by tier: what the dataset holds. "
           "The `test` split isn't shown, since it is never inspected item by item (spec §9). "
           "Written by `naa dev-items`.", "",
           "In each item, the text attributed to a named actor is highlighted, with one style per actor, and the "
           "distractors are in italics (spec §5.3). The legend after the text says who each style stands for. "
           "Hover over a span to see its speaker and levels (spec §3), or its distractor type.", "",
           "| Tier | Name | Items | Segments |", "| --- | --- | --- | --- |"]
    out += [f"| [{t}](#{t.lower()}) | {TIER_NAMES[t][0]} | {len(its)} | {sum(len(i['segments']) for i in its)} |"
            for t, its in by_tier.items()]
    out.append("")
    for tier, its in by_tier.items():
        name, difficulty = TIER_NAMES[tier]
        out += [f"## {tier}", "", f"**{name}.** {difficulty}. Caps: {_caps(tier)}.", ""]
        for n, i in enumerate(its):
            source = i["source"]
            info = [i["item_id"]] + (["prototype"] if i["item_id"] in marked else [])
            if i.get("tier_breaks"):
                info.append("breaks the tier below on " + ", ".join(i["tier_breaks"]))
            out += (["---", ""] if n else []) + _text(i) + ["", _legend(i), ""]
            if source.get("adapted"):
                out += [f"<sub>Adapted: {html.escape(source['adaptation'] or '', quote=False)}</sub>", ""]
            out += [f"<sub>{html.escape(' · '.join(info + [source['license']]), quote=False)}. "
                    f"{html.escape(source['attribution_line'], quote=False)}</sub>", ""]
    return "\n".join(out)
