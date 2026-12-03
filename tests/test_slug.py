import unittest

from textkit.slug import slugify


class SlugTest(unittest.TestCase):
    def test_joins_words_with_dashes(self):
        self.assertEqual(slugify("Release Notes"), "release-notes")

    def test_drops_punctuation(self):
        self.assertEqual(slugify("What's New?"), "what-s-new")


if __name__ == "__main__":
    unittest.main()
