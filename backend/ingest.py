# Import required libraries

import os  # Used to work with folders and file paths
from langchain_community.document_loaders import PyPDFLoader # PyPDFLoader helps us read PDF files and extract text page by page
from langchain_text_splitters import RecursiveCharacterTextSplitter # Split long text into smaller chunks

# Define the folder where PDFs are stored
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "documents")


# Function to load PDF documents
def load_documents():

    documents = []  # This list will store all extracted pages

    # Loop through all files inside the documents directory
    for filename in os.listdir(DATA_PATH):

        # Process only PDF files
        if filename.endswith(".pdf"):

            # Create the full file path (important for Windows/Linux)
            file_path = os.path.join(DATA_PATH, filename)

            # Initialize the PDF loader
            loader = PyPDFLoader(file_path)

            # Load the PDF pages and add them to our documents list
            documents.extend(loader.load())

    # Return all loaded pages
    return documents

# Function to split documents into chunks
def split_documents(documents):

    #Intialize the text splitter with desired chunk size and overlap
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,      # Max characters per chunk
        chunk_overlap=100    # Overlap to preserve context
    )

    # Perform the actual splitting
    chunks = splitter.split_documents(documents)

    return chunks


# Run the script directly (for testing)
if __name__ == "__main__":

    # Load the documents from the folder
    docs = load_documents()

    # Print how many pages were loaded
    print(f"Loaded {len(docs)} pages")

    # Split documents into chunks
    chunks = split_documents(docs)
    print(f"Created {len(chunks)} chunks")

    # Display one sample chunk
    print("\nSample chunk:\n")
    print(chunks[0].page_content)
    
