import psycopg2
from app.services.embedding_service import EmbeddingService

class VectorService:
    def __init__(self, db_url: str):
        self.conn = psycopg2.connect(db_url)
        self.embedder = EmbeddingService()

    def search(self, query: str, top_k: int = 5):
        embedding = self.embedder.generate_embedding(query).tolist()

        with self.conn.cursor() as cur:
            cur.execute(
                """
                SELECT content, 1 - (embedding <=> %s) AS similarity
                FROM documents
                ORDER BY embedding <=> %s
                LIMIT %s
                """,
                (embedding, embedding, top_k)
            )
            return cur.fetchall()
