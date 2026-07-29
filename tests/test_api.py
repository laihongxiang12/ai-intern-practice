import unittest

from fastapi.testclient import TestClient

from app.database import Base, engine
from app.main import app


class APITest(unittest.TestCase):
    def setUp(self):
        Base.metadata.drop_all(bind=engine)
        Base.metadata.create_all(bind=engine)
        self.client = TestClient(app)

    def tearDown(self):
        Base.metadata.drop_all(bind=engine)

    def test_health(self):
        response = self.client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {"status": "ok", "service": "ai-intern-practice"},
        )

    def test_upload_document_and_chat(self):
        upload_response = self.client.post(
            "/documents/upload",
            files={
                "file": (
                    "sample.txt",
                    "RAG means retrieval augmented generation.",
                    "text/plain",
                )
            },
        )
        self.assertEqual(upload_response.status_code, 200)
        upload_body = upload_response.json()
        self.assertEqual(upload_body["document"]["filename"], "sample.txt")
        self.assertEqual(upload_body["chunk_count"], 1)

        documents_response = self.client.get("/documents")
        self.assertEqual(documents_response.status_code, 200)
        self.assertEqual(len(documents_response.json()), 1)

        chunks_response = self.client.get("/documents/1/chunks")
        self.assertEqual(chunks_response.status_code, 200)
        self.assertEqual(len(chunks_response.json()), 1)

        chat_response = self.client.post(
            "/chat",
            json={"question": "what is rag?", "top_k": 3},
        )
        self.assertEqual(chat_response.status_code, 200)
        chat_body = chat_response.json()
        self.assertEqual(chat_body["question"], "what is rag?")
        self.assertGreaterEqual(len(chat_body["sources"]), 1)

    def test_chat_requires_question(self):
        response = self.client.post("/chat", json={})

        self.assertEqual(response.status_code, 422)

    def test_upload_rejects_unsupported_file_type(self):
        response = self.client.post(
            "/documents/upload",
            files={"file": ("image.jpg", b"not really an image", "image/jpeg")},
        )

        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
