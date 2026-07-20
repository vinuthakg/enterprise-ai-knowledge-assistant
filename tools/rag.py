import os

from tools.document_loader import DocumentLoader
from tools.text_chunker import chunk_text
from tools.embedding import create_embeddings, model
from tools.vector_store import VectorStore


class RAG:

    def __init__(self):
        self.loader = DocumentLoader()
        self.vector_store = None

    def load_documents(self, folder_path):

        all_chunks = []
        metadata = []

        for file_name in os.listdir(folder_path):

            file_path = os.path.join(folder_path, file_name)

            if not os.path.isfile(file_path):
                continue

            try:
                text = self.loader.load(file_path)

                chunks = chunk_text(text)

                for chunk_id, chunk in enumerate(chunks):

                    all_chunks.append(chunk)

                    metadata.append({
                        "document": file_name,
                        "chunk_id": chunk_id,
                        "text": chunk
                    })

                print(f"Loaded: {file_name}")

            except Exception as e:
                print(f"Skipped {file_name}: {e}")

        embeddings = create_embeddings(all_chunks)

        dimension = len(embeddings[0])

        self.vector_store = VectorStore(dimension)

        self.vector_store.add(embeddings, metadata)

        print(f"\nIndexed {len(all_chunks)} chunks.")

    def retrieve(self, query, k=3):

        query_embedding = model.encode(query)

        results = self.vector_store.search(query_embedding, k)

    # Lower score = better match (L2 distance)
        if not results or results[0]["score"] > 1.5:
            return None

        return results