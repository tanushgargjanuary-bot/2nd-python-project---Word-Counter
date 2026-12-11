import importlib.machinery
import importlib.util
from pathlib import Path
import unittest


path = Path(__file__).parents[1] / "Code"
loader = importlib.machinery.SourceFileLoader("word_counter", str(path))
spec = importlib.util.spec_from_loader(loader.name, loader)
word_counter = importlib.util.module_from_spec(spec)
loader.exec_module(word_counter)


class WordCounterTests(unittest.TestCase):
    def test_counts_characters_words_and_vowels(self):
        self.assertEqual(word_counter.count_text("Hello, world!"), (13, 2, 3))

    def test_empty_input(self):
        self.assertEqual(word_counter.count_text(""), (0, 0, 0))

    def test_whitespace_only_input(self):
        self.assertEqual(word_counter.count_text("  \n\t"), (4, 0, 0))


if __name__ == "__main__":
    unittest.main()
