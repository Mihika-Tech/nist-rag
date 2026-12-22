from pathlib import Path
from ragapp.schemas import EvalItem


def load_eval_items(path: Path) -> list[EvalItem]:
    lines = path.read_text(encoding="utf-8").splitlines()
    return [EvalItem.model_validate_json(l) for l in lines if l.strip()]