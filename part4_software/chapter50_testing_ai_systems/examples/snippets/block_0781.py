class FakeRAGService:
    def is_ready(self):
        return True

    def list_documents(self):
        return [{"source": "sample_policy.md", "chunks": 2}]

    def count_chunks(self):
        return 2

    def ask(self, question: str, conversation_id: str):
        return {
            "status": "generated",
            "answer": "The waiting period is 30 days [S1].",
            "sources": [
                {
                    "label": "S1",
                    "source": "sample_policy.md",
                    "page": 1,
                    "chunk_index": 0,
                    "similarity": 0.91,
                }
            ],
            "citation_warnings": [],
            "chat_model": "test-model",
        }
