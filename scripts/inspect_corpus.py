from pathlib import Path
from ragapp.ingest import load_corpus

corpus = load_corpus(Path("data/raw"))
for doc_id, pages in corpus.items():
    total_chars = sum(len(p.text) for p in pages)
    empty = [p.page for p in pages if len(p.text.strip()) < 50]
    print(f"{doc_id}: {len(pages)} pages, {total_chars:,} chars, near-empty pages: {empty}")

sample = corpus["nist-sp-800-63b-4"][20]
print("\n--- sample page ---\n", sample.text[:800])