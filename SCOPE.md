# Scope

## Goal
A question-answering assistant over four NIST cybersecurity publications (CSF 2.0, SP 800-61r3, SP 800-63-4, SP 800-63B-4) that cites the exact passages it used, with a measured evaluation, not just a demo.

## In scope
- Text-based PDFs, ingestion → chunking → embeddings → retrieval → cited answers
- 30-question eval set (20 dev / 10 test): 20 single-passage, 5 multi-passage, 5 unanswerable
- Metrics: Recall@5, MRR, answer correctness, citation accuracy, refusal rate,
  closed-book baseline
- One measured improvement (chunking or reranking), tuned on dev, reported on test
- Free deployment (local Ollama for dev/eval; free API tier for the hosted demo)

## Out of scope
Auth, multiple users, chat memory, agents, fine-tuning, scanned/OCR PDFs, tables-heavy documents

## Known limitations
- 30 questions is enough to spot large differences, not to make statistical claims
- I wrote the questions myself, so they may share my blind spots