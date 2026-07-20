from sentence_transformers import SentenceTransformer
from config import EMBEDDING_MODEL
# Load once when the application starts
model = SentenceTransformer(EMBEDDING_MODEL)


def create_embeddings(chunks):
    """
    Creates embeddings for all text chunks.
    """

    embeddings = model.encode(chunks)

    return embeddings
