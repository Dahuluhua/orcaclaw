---
name: literature-guidance
description: Proactively use PaperQA for specialized or method-sensitive chemistry decisions, and extend local libraries when evidence is absent.
---
# Literature guidance

PaperQA provides literature context for scientific decisions. It is not ORCA documentation, current calculation evidence, or a substitute for parsing computed results.

## Choose the smallest useful action

- Use `query_literature_guidance` when method selection, reference choices, benchmark context, interpretation limits, or a specialized property needs published support.
- Skip it for mechanical execution when the user already supplied a complete protocol and no literature comparison was requested.
- Use `query_orca_manual_kg` instead for ORCA keywords, modules, syntax, and input/output conventions.
- Use `list_literature_libraries` only when the relevant library name is unknown.

Query an existing index before downloading more papers. Ask a narrow question tied to the target system or chemical class, requested observable, planned method, and the caveat that affects the decision. Pass `run_id` when a run exists so the result has provenance.

For a difficult method-dependent problem, actively judge whether the returned citations answer the specific scientific decision. Zero cited sources or off-target papers are not evidence that the search is unnecessary. Change the focused English search terms, start `ingest_literature_papers` in that turn, and query the updated index after its callback. Ingest lets its LLM review up to roughly 50 compact discovery candidates; `target_papers` is the bounded goal for usable papers to download and index, not the candidate count. For the same unresolved decision, revise an unsuccessful search and try again when a materially different query could find better evidence; do not repeat an identical query. Ingest returns an acquisition/index summary, not an answer.

Use a partially answered, cited result for the parts it actually supports and continue searching only for the unresolved parts. A selector, download, or indexing failure is a tool failure, not evidence that relevant literature does not exist; do not replace missing cited evidence with remembered chemical knowledge.

When the user supplies a DOI, deposition identifier, paper title, or supporting-information source, use it directly in a focused acquisition query before declaring the source unavailable. An empty existing-library answer establishes only that the indexed library did not answer; it is not an acquisition attempt.

Use the cited result in the next scientific choice: state which method, active space, observable, or limitation it supports and what changed in the plan. Passing `run_id` keeps the full answer and source list in the run even though the prompt-facing result is bounded.

## Asynchronous boundary

Query and ingest may return a non-terminal background-task envelope. That means the work was accepted, not that evidence exists. Wait for its same-Session terminal callback; do not poll, duplicate, replace, refine, or judge a still-running query in the same turn. On callback, call the indicated inspection action once. Only a completed answer may guide the computation or a further focused search.

Keep tool input small. A query needs only the scientific question and, when needed, the library name. Ingest exposes only focused search queries, a bounded usable-paper target, and optional year or venue limits; discovery breadth, download, provider, PDF, worker, and index settings are internal defaults.

## Evidence boundary

Use only the returned answer and cited sources. A failed answer, zero cited sources, a title/DOI recalled by the model, or a search snippet does not support a numerical benchmark or mechanistic claim. If support is weak or absent, omit the unsupported literature number, say what is missing, and treat the method choice as an explicit assumption or extrapolation. Never claim that literature validates a particular OpenClaw result: final claims about the current calculation still require its exact input, job, parser record, and raw ORCA evidence.
