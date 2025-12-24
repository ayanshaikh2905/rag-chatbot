# Import required libraries
import faiss  # Facebook AI Similarity Search
import numpy as np

# Function to create a FAISS vector store
def create_vector_store(embeddings):

    # Convert embeddings to a NumPy array (FAISS requires this)
    embedding_array = np.array(embeddings).astype("float32")

    # Get the dimension of vectors (e.g., 384)
    vector_dimension = embedding_array.shape[1]

    # Create a FAISS index using L2 (Euclidean) distance
    index = faiss.IndexFlatL2(vector_dimension)

    # Add all vectors to the index
    index.add(embedding_array)

    return index

# Test vector store creation
if __name__ == "__main__":

    # Fake embeddings for testing (3 vectors, dimension 4)
    sample_embeddings = [
        [0.1, 0.2, 0.3, 0.4],
        [0.11, 0.21, 0.29, 0.41],
        [0.9, 0.8, 0.7, 0.6]
    ]
    # Create the vector store
    index = create_vector_store(sample_embeddings)
    # Print total number of vectors in the index
    print(f"Total vectors in index: {index.ntotal}")
