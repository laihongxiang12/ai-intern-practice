import unittest

from app.services.embeddings import cosine_similarity, embed_text
from app.services.text_splitter import split_text


class TextSplitterTest(unittest.TestCase):
    def test_split_short_text(self):
        chunks = split_text("hello rag", chunk_size=20, overlap=5)
        self.assertEqual(chunks, ["hello rag"])

    def test_split_long_text_with_overlap(self):
        chunks = split_text("abcdefghij", chunk_size=4, overlap=1)
        self.assertEqual(chunks, ["abcd", "defg", "ghij"])


class EmbeddingTest(unittest.TestCase):
    def test_same_text_has_higher_similarity(self):
        query = embed_text("rag document search")
        same = embed_text("rag document search")
        different = embed_text("banana orange apple")

        self.assertGreater(cosine_similarity(query, same), cosine_similarity(query, different))


if __name__ == "__main__":
    unittest.main()

