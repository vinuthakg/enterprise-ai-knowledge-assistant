import faiss
import numpy as np


class VectorStore:

    def __init__(self, dimension):
        self.index = faiss.IndexFlatL2(dimension)
        self.records = []

    def add(self, embeddings, records):

        embeddings = np.array(embeddings).astype("float32")

        self.index.add(embeddings)

        self.records.extend(records)

    def search(self, query_embedding, k=3):

        query_embedding = np.array([query_embedding]).astype("float32")

        distances, indices = self.index.search(query_embedding, k)

        results = []

        for distance, idx in zip(distances[0], indices[0]):

            if idx == -1:
                continue

            record = self.records[idx].copy()
            record["score"] = float(distance)

            results.append(record)

        return results