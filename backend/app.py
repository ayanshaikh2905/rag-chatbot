# -----------------------------------
# Imports
# -----------------------------------

from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

# Import RAG components
from query import retrieve_relevant_chunks
from llm import generate_answer


# -----------------------------------
# Initialize FastAPI app
# -----------------------------------

app = FastAPI(
    title="RAG Chatbot API",
    description="A Retrieval-Augmented Generation backend using FAISS + LLM",
    version="1.0.0"
)

# -----------------------------------
# Enable CORS (CRITICAL for frontend)
# -----------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],          # allow frontend (Live Server)
    allow_credentials=True,
    allow_methods=["*"],          # includes POST + OPTIONS
    allow_headers=["*"],
)


# -----------------------------------
# Request body schema
# -----------------------------------

class QuestionRequest(BaseModel):
    question: str


# -----------------------------------
# Prompt builder
# -----------------------------------

def build_prompt(context_chunks, question):
    """
    Forces the LLM to answer ONLY using retrieved context.
    Prevents hallucinations.
    """

    context_text = "\n\n".join(context_chunks)

    prompt = f"""
You are a helpful assistant.
Answer the question ONLY using the context below.
If the answer is not present in the context, say "I don't know".

Context:
{context_text}

Question:
{question}

Answer:
"""
    return prompt


# -----------------------------------
# Debug GET route (IMPORTANT)
# -----------------------------------

@app.get("/ask")
def ask_get():
    """
    Helps avoid confusion when /ask is opened in browser.
    """
    return {"message": "Use POST /ask with JSON body"}


# -----------------------------------
# RAG POST endpoint
# -----------------------------------

@app.post("/ask")
def ask_question(request: QuestionRequest):
    """
    End-to-end RAG pipeline.
    """

    # Step 1: Retrieve relevant context
    context_chunks = retrieve_relevant_chunks(request.question, top_k=3)

    # Step 2: Build grounded prompt
    prompt = build_prompt(context_chunks, request.question)

    # Step 3: Generate answer
    answer = generate_answer(prompt)

    return {
        "question": request.question,
        "answer": answer,
        "sources": context_chunks
    }
