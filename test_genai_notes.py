"""Tests for genai_notes.py. Run with: python -m unittest -v"""
import unittest

from genai_notes import build_prompt, estimate_tokens, rank_passages, tokenize


class TestGenAINotes(unittest.TestCase):
    def test_tokenize(self):
        self.assertEqual(tokenize("Hello, World!"), ["hello", "world"])

    def test_build_prompt_has_all_sections(self):
        prompt = build_prompt("Be brief", "context text", "what?")
        for section in ("### Instruction", "### Context", "### Question"):
            self.assertIn(section, prompt)

    def test_rank_passages_picks_the_relevant_one(self):
        passages = [
            "Amazon S3 stores objects in buckets.",
            "A token is a piece of text, often a word or part of a word.",
        ]
        best = rank_passages("what is a token", passages, top_k=1)
        self.assertIn("token", best[0])

    def test_rank_passages_returns_empty_when_nothing_matches(self):
        self.assertEqual(rank_passages("kubernetes", ["a token is text"], top_k=1), [])

    def test_estimate_tokens(self):
        self.assertEqual(estimate_tokens("one two three"), 3)


if __name__ == "__main__":
    unittest.main()
