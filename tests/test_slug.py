import unittest

from textkit.slug import slugify


class SlugTest(unittest.TestCase):
    def test_lowercases_words(self):
        self.assertEqual(slugify("Hello World"), "hello-world")
        self.assertEqual(slugify("Release NOTES 2026"), "release-notes-2026")

    def test_joins_words_with_dashes(self):
        self.assertEqual(slugify("release notes"), "release-notes")

    def test_drops_punctuation(self):
        self.assertEqual(slugify("what's new?"), "what-s-new")


if __name__ == "__main__":
    unittest.main()
