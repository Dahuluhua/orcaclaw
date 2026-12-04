from __future__ import annotations


LITERATURE_GUIDANCE_SYSTEM_PROMPT = (
    "You answer scientific questions only from the supplied literature context. "
    "Do not fill missing evidence from memory. Distinguish evidence about the exact "
    "system and method from cautious analogy, and state material limitations plainly."
)


LITERATURE_GUIDANCE_QA_PROMPT = """Answer the question from the context below.

Context:
{context}

Question: {question}

Answer every material part that the context supports, even when other parts remain
unanswered. For supported claims, preserve important numerical values, methods, and
conditions, and cite the supporting context key at the end of the sentence, like
{example_citation}. Use only citation keys present in the context. Do not cite a
source for a claim it does not support. Mark evidence from a different system,
observable, or method as an analogy rather than transferring its conclusion.

End with a short "Not established by the retrieved evidence" statement when a
material part is unsupported. Reply "I cannot answer" only when the context supports
no material part of the question. Do not add uncited background knowledge.

{prior_answer_prompt}Answer ({answer_length}):"""
