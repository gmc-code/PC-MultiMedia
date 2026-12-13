"""Rebuild the glossary flash cards and flash quiz pages from the glossary.

Run this after you add, remove or change a word in docs/course/glossary.rst.

How to run it (from the PC-MultiMedia folder):

    python ignore/py_tools/make_glossary_study_pages.py

It rewrites these two files, then prints how many words it found in each section:

    docs/course/glossary_flashcards.rst   (flip cards: word on the front, meaning on the back)
    docs/course/glossary_flashquiz.rst    (quiz: shows the meaning, then the word)

Then rebuild the site as usual (for example: make html, run from the docs folder).

How it reads the glossary:

* Each section heading (a title underlined with ----) becomes a section of cards.
* Every term in a ".. glossary::" block becomes one card. The term is indented
  3 spaces and its meaning 6 spaces, as in the glossary page now.
* Markup such as **bold**, ``code`` and :doc:`links` is turned into plain text.
  A "See :doc:`...`" sentence is left out.
* In the quiz, the word (and each long word in it) is replaced with _____ where
  the meaning uses it, so the meaning does not give the answer away.
"""

import re
import sys
from pathlib import Path

# This file is in PC-MultiMedia/ignore/py_tools, so the docs folder is three levels up.
DOCS = Path(__file__).resolve().parent.parent.parent / "docs"
GLOSSARY = DOCS / "course" / "glossary.rst"
CARDS_PAGE = DOCS / "course" / "glossary_flashcards.rst"
QUIZ_PAGE = DOCS / "course" / "glossary_flashquiz.rst"

# Short words that are not blanked out in the quiz, e.g. the "and" in "Squash and stretch".
SKIP_WORDS = {"and", "the", "for", "with", "out"}

CARDS_HEADER = """=========================
Glossary flash cards
=========================

Study every word in the :doc:`glossary` with flip cards. Read the word, say what
it means, then turn the card over to check.

* Press **Knew it**, **Unsure** or **Didn't know**. Words you do not know come
  back sooner, and your progress is saved in this browser.
* Use **Settings** to choose which sections to study, or tick **Back first**
  to see the meaning first and guess the word.

Want something quicker? Try the :doc:`glossary_flashquiz`.

.. flashcards:: Multimedia glossary
   :id: y10mm-glossary-all
   :shuffle:

"""

QUIZ_HEADER = """=========================
Glossary flash quiz
=========================

A quick review of every word in the :doc:`glossary`. Each slide shows what a
word means. Say the word before the answer appears. Blanks (_____) hide the
word, or part of it, where the meaning uses it.

Use **Settings** to change the speed or choose which sections to review. For
study that remembers what you know, use the :doc:`glossary_flashcards`.

.. flashquiz:: Multimedia glossary quiz
   :question-time: 10
   :answer-time: 4
   :shuffle:

"""


def read_glossary(path):
    """Return a list of sections: {"name": ..., "items": [[term, meaning], ...]}."""
    lines = path.read_text(encoding="utf-8").splitlines()
    sections, current, in_glossary, term = [], None, False, None
    for i, line in enumerate(lines):
        is_heading = (i + 1 < len(lines) and re.match(r"^-{3,}$", lines[i + 1])
                      and line.strip() and not line.startswith(" "))
        if is_heading:
            current = {"name": line.strip(), "items": []}
            sections.append(current)
            in_glossary = False
            continue
        if line.startswith(".. glossary::"):
            in_glossary = True
            continue
        if not in_glossary:
            continue
        if line and not line.startswith(" "):
            in_glossary = False
            continue
        if re.match(r"^   \S", line) and not line.strip().startswith(":"):
            term = [line.strip(), ""]
            current["items"].append(term)
        elif re.match(r"^      \S", line) and term:
            term[1] += " " + line.strip()
    return [s for s in sections if s["items"]]


def plain(text):
    """Turn reStructuredText markup into plain text for a card."""
    text = re.sub(r"\s*See :doc:`[^`]*`\.?", "", text)
    text = re.sub(r":\w+:`([^`<]*?)(\s*<[^>]*>)?`", r"\1", text)
    text = re.sub(r"`([^`<]*?)\s*<[^>]*>`_+", r"\1", text)
    text = text.replace("**", "").replace("``", "").replace("|", "/")
    text = re.sub(r"(?<!\w)\*([^*]+)\*", r"\1", text)
    return re.sub(r"\s+", " ", text).strip()


def blank_out(term, meaning):
    """Hide the term (and each long word of it) inside its own meaning."""
    words = [w for w in re.split(r"[\s/()]+", term)
             if len(w) > 2 and w.lower() not in SKIP_WORDS]
    for word in [term] + words:
        meaning = re.sub(r"(?i)\b" + re.escape(word) + r"\w*", "_____", meaning)
    return meaning


def main():
    sections = read_glossary(GLOSSARY)
    cards, quiz = [], []
    for section in sections:
        cards.append("   # " + section["name"])
        quiz.append("   # " + section["name"])
        for term, meaning in section["items"]:
            term, meaning = plain(term), plain(meaning)
            cards.append(f"   {term} | {meaning}")
            quiz.append(f"   {blank_out(term, meaning)} | {term}")
        cards.append("")
        quiz.append("")

    CARDS_PAGE.write_text(CARDS_HEADER + "\n".join(cards).rstrip() + "\n",
                          encoding="utf-8", newline="\n")
    QUIZ_PAGE.write_text(QUIZ_HEADER + "\n".join(quiz).rstrip() + "\n",
                         encoding="utf-8", newline="\n")

    total = sum(len(s["items"]) for s in sections)
    for section in sections:
        print(f"  {section['name']}: {len(section['items'])} words")
    print(f"Done: {total} words written to {CARDS_PAGE.name} and {QUIZ_PAGE.name}")


if __name__ == "__main__":
    if not GLOSSARY.exists():
        sys.exit(f"Cannot find the glossary at {GLOSSARY}")
    main()
