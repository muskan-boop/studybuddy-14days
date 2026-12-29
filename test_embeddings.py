from Studybuddy.kb import get_embeddings
import math
from itertools import combinations

# Initialize embedding model
embeddings = get_embeddings()

# Six sentences
sentences = [
    "Machine learning allows computers to learn from data.",
    "Supervised learning uses labelled datasets for training.",
    "Neural networks are widely used in deep learning.",
    "The weather is sunny today.",
    "I enjoy playing cricket with my friends.",
    "Cooking pasta requires boiling water."
]

# Generate embeddings
vectors = embeddings.embed_documents(sentences)


# Cosine similarity function
def cosine_similarity(v1, v2):

    dot_product = sum(a * b for a, b in zip(v1, v2))

    magnitude1 = math.sqrt(sum(a * a for a in v1))
    magnitude2 = math.sqrt(sum(b * b for b in v2))

    return dot_product / (magnitude1 * magnitude2)


# Compare every pair
print("\nCOSINE SIMILARITY RESULTS\n")

for i, j in combinations(range(len(sentences)), 2):

    score = cosine_similarity(vectors[i], vectors[j])

    print(f"\nSentence {i+1}: {sentences[i]}")
    print(f"Sentence {j+1}: {sentences[j]}")
    print(f"Similarity Score: {score:.4f}")