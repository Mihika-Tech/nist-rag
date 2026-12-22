from pathlib import Path

import pytest

from ragapp.eval_data import load_eval_items
from ragapp.ingest import load_corpus, normalize

ROOT = Path(__file__).parents[1]
RAW_DIR = ROOT / "data" / "raw"
QUESTIONS = ROOT / "eval" / "questions.jsonl"


@pytest.fixture(scope="module")
def corpus():
    docs = load_corpus(RAW_DIR)
    if not docs:
        pytest.skip("no PDFs in data/raw yet")
    return docs


def test_every_gold_quote_is_on_its_stated_page(corpus):
    errors = []
    for item in load_eval_items(QUESTIONS):
        for ev in item.evidence:
            pages = corpus.get(ev.doc_id)
            if pages is None:
                errors.append(f"{item.id}: unknown doc_id '{ev.doc_id}'")
            elif ev.page > len(pages):
                errors.append(f"{item.id}: page {ev.page} > {len(pages)} pages")
            elif normalize(ev.quote) not in normalize(pages[ev.page - 1].text):
                errors.append(f"{item.id}: quote not found on {ev.doc_id} p.{ev.page}")
    assert not errors, "\n".join(errors)