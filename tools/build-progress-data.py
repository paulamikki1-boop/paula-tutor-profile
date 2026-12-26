#!/usr/bin/env python3
"""Build resources/my-progress/data.js: the question and card ids, by topic, that the My Progress page counts.

Run from the repository root after adding or changing multiple-choice questions or flashcards:
    python3 tools/build-progress-data.py
"""
import html
import json
import pathlib
import re

RES = pathlib.Path(__file__).resolve().parent.parent / "resources"
# Economics groups its quiz differently from its flashcards: quiz topic -> flashcard topic
GROUP = {"economics": {"markets": "allocation-of-resources", "elasticity": "allocation-of-resources",
                       "households": "microeconomic-decision-makers", "firms": "microeconomic-decision-makers",
                       "government-policy": "government-macroeconomy", "growth-inflation": "government-macroeconomy"}}


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


cards_page = (RES / "igcse-flashcards/index.html").read_text()
out = []
for sub in re.split(r'(?=<section class="subj")', cards_page)[1:]:
    sid, tiers = re.match(r'<section class="subj" id="(\w+)" data-lv="(\d)"', sub).groups()
    topics = {}
    for deck in re.split(r'(?=<section class="deck")', sub)[1:]:
        tid = re.match(r'<section class="deck" id="[\w-]+" data-n="([\w-]+)"', deck).group(1)
        cards = [[m.group(2), int("sup" in m.group(0).split(">")[0])] for m in re.finditer(r'<div( class="[^"]*")? data-c="(\w+)"[^>]*>', deck)]
        topics[tid] = {"id": tid, "t": text(re.search(r"<h3[^>]*>(.*?)</h3>", deck, re.S).group(1)), "c": cards, "q": []}
    quiz = RES / f"igcse-{sid}-multiple-choice/index.html"
    if quiz.exists():
        for sec in re.split(r'(?=<section class="topic")', quiz.read_text())[1:]:
            qid = re.match(r'<section class="topic" data-topic="([\w-]+)"', sec).group(1)
            home = topics[GROUP.get(sid, {}).get(qid, qid)]      # KeyError = a quiz topic with no matching flashcard topic
            qs = [[m.group(2), int(m.group(3)), int("sup" in m.group(1).split())]
                  for m in re.finditer(r'<li class="(mcq[^"]*)" data-q="(\w+)" data-a="(\d)"', sec)]
            home["q"].append({"id": qid, "q": qs})
    ids = [c[0] for t in topics.values() for c in t["c"]] + [q[0] for t in topics.values() for g in t["q"] for q in g["q"]]
    assert len(ids) == len(set(ids)), f"duplicate id in {sid}"
    out.append({"id": sid, "n": sid.capitalize(), "tiers": int(tiers), "quiz": int(quiz.exists()), "topics": list(topics.values())})
    print(sid, len(topics), "topics,", sum(len(t["c"]) for t in topics.values()), "cards,", sum(len(g["q"]) for t in topics.values() for g in t["q"]), "questions")

(RES / "my-progress/data.js").write_text(
    "// made by tools/build-progress-data.py; do not edit by hand\nwindow.PT_PROGRESS = " + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + ";\n")
