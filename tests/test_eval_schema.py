from pathlib import Path
import pytest
from ragapp.schemas import EvalItem

QUESTIONS = Path(__file__).parents[1] / "eval" / "questions.jsonl"

def load_items():
    lines = QUESTIONS.read_text(encoding="utf-8").splitlines()
    return [EvalItem.model_validate_json(l) for l in lines if l.strip()]

def test_questions_file_is_valid_and_ids_unique():
    ids = [item.id for item in load_items()]
    assert len(ids) == len(set(ids))

def test_unanswerable_with_evidence_is_rejected():
    with pytest.raises(ValueError):
        EvalItem(id="x", question="q?", type="unanswerable",
                 expected_answer="Not covered", split="dev",
                 evidence=[{"doc_id": "a", "page": 1, "quote": "a long enough quote"}])