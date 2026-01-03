from drift.embedding import get_embedding
from drift.similarity import cosine_similarity
from drift.drift_detector import detect_drift
from drift.adaptive_threshold import compute_threshold

messages = [
    "I have headache and fever",
    "What medicine should I take?",
    "Book a flight to Delhi",
    "Find hotels near airport"
]

embeddings = [get_embedding(m) for m in messages]

similarities = []
for i in range(1, len(embeddings)):
    sim = cosine_similarity(embeddings[i-1], embeddings[i])
    similarities.append(sim)

threshold = compute_threshold(similarities)

print("Adaptive Threshold:", threshold)

for i, sim in enumerate(similarities):
    drift = detect_drift(sim, threshold)
    print(f"Turn {i+1} → {i+2} | Similarity: {sim:.2f} | Drift: {drift}")