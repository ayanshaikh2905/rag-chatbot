# Import required libraries
import numpy as np

# Function to perform semantic search

def semantic_search(query_embedding, index, text_chunks, top_k=3):

    # Convert query embedding into NumPy array (FAISS expects this format)
    query_vector = np.array([query_embedding]).astype("float32")

    # Perform similarity search
    # distances → how close vectors are
    # indices → positions of closest vectors in the index
    distances, indices = index.search(query_vector, top_k)

    # Retrieve the corresponding text chunks
    results = []
    for idx in indices[0]:
        results.append(text_chunks[idx])

    return results

# Test semantic search

# Import required modules
from ingest import load_documents, split_documents
from embeddings import generate_embeddings
from vector_store import create_vector_store

# Full retrieval pipeline
def retrieve_relevant_chunks(question, top_k=3):

    # Step 1: Load raw PDF pages
    documents = load_documents()

    # Step 2: Split documents into chunks
    chunks = split_documents(documents)

    # Extract plain text from chunk objects
    chunk_texts = [chunk.page_content for chunk in chunks]

    # Step 3: Generate embeddings for document chunks
    chunk_embeddings = generate_embeddings(chunk_texts)

    # Step 4: Create FAISS vector store
    index = create_vector_store(chunk_embeddings)

    # Step 5: Generate embedding for the user question
    query_embedding = generate_embeddings([question])[0]

    # Step 6: Perform semantic search
    results = semantic_search(
        query_embedding=query_embedding,
        index=index,
        text_chunks=chunk_texts,
        top_k=top_k
    )

    return results

# Test full retrieval pipeline

if __name__ == "__main__":

    user_question = "How does RAG reduce hallucinations?"

    retrieved_chunks = retrieve_relevant_chunks(user_question)

    print("\nRetrieved context:\n")
    for chunk in retrieved_chunks:
        print("-", chunk)
