"""Concept notes from AWS Educate Introduction to Generative AI, as runnable code.

Three ideas from the course are turned into small, testable pieces:
tokenisation, a prompt template, and a retrieval ranking that shows how context
gets selected before it is handed to a foundation model.
"""
import math
import re
from collections import Counter


def tokenize(text: str) -> list:
    """Split text the way a model's tokenizer roughly does: lowercase word pieces."""
    return re.findall(r"[a-z0-9']+", text.lower())


def build_prompt(instruction: str, context: str, question: str) -> str:
    """A prompt template: instruction, then context, then the question."""
    return (
        f"### Instruction\n{instruction.strip()}\n\n"
        f"### Context\n{context.strip()}\n\n"
        f"### Question\n{question.strip()}\n"
    )


def _cosine(a: Counter, b: Counter) -> float:
    common = set(a) & set(b)
    numerator = sum(a[t] * b[t] for t in common)
    denom_a = math.sqrt(sum(v * v for v in a.values()))
    denom_b = math.sqrt(sum(v * v for v in b.values()))
    if denom_a == 0 or denom_b == 0:
        return 0.0
    return numerator / (denom_a * denom_b)


def rank_passages(question: str, passages: list, top_k: int = 2) -> list:
    """Retrieval step: rank passages by token overlap with the question."""
    q = Counter(tokenize(question))
    scored = [(_cosine(q, Counter(tokenize(p))), p) for p in passages]
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [p for score, p in scored[:top_k] if score > 0]


def estimate_tokens(text: str) -> int:
    """Rough token count, useful when checking a prompt fits a context window."""
    return len(tokenize(text))
