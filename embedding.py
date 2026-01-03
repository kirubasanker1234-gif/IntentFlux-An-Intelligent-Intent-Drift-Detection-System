from sentence_transformers import SentenceTransformer
model = SentenceTransformer("all-MiniLM-L6-v2")
def get_embedding(text: str):
    """
    Convert text into a dense vector embedding using SBERT.
    """
    embedding = model.encode(text, convert_to_numpy=True)
    return embedding