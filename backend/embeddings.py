# Import required libraries

from sentence_transformers import SentenceTransformer # HuggingFace embedding model

# Load embedding model (once)
# We use a small, fast, industry-standard model
# This converts text into a fixed-length numeric vector
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")



# Function to generate embeddings
def generate_embeddings(text_chunks):

    # Convert text chunks into vectors
    embeddings = embedding_model.encode(
        text_chunks,          # List of text inputs
        show_progress_bar=True
    )

    return embeddings

# Test embeddings generation
if __name__ == "__main__":

    # Sample text chunks (simulate ingestion output)
    sample_chunks = [
        "Retrieval Augmented Generation improves LLM accuracy.",
        "Embeddings represent text as numerical vectors."
    ]

    vectors = generate_embeddings(sample_chunks)

    # Print number of vectors
    print(f"Number of vectors: {len(vectors)}")

    # Print vector length (important!)
    print(f"Vector dimension: {len(vectors[0])}")
