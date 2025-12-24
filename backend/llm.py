# Import required libraries
import subprocess

# Function to call local LLM via Ollama
import subprocess


def generate_answer(prompt):

    try:
        result = subprocess.run(
            ["ollama", "run", "llama3"],
            input=prompt,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore"
        )
        return result.stdout.strip()

    except subprocess.TimeoutExpired:
        return "LLM timed out. Make sure Ollama is running and the model is downloaded."


# Test LLM call
if __name__ == "__main__":

    test_prompt = """
        You are a helpful assistant.

        Question:
        What is Retrieval-Augmented Generation?

        Answer:
    """

    response = generate_answer(test_prompt)
    print(response)
