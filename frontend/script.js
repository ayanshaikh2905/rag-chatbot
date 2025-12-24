async function askQuestion() {
  const input = document.getElementById("question-input");
  const chatBox = document.getElementById("chat-box");
  const question = input.value.trim();

  if (!question) return;

  // Display user message
  chatBox.innerHTML += `
    <div class="message user">You: ${question}</div>
  `;
  input.value = "";

  // Call FastAPI backend
  const response = await fetch("http://127.0.0.1:8000/ask", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ question }),
  });

  const data = await response.json();

  // Display bot answer
  chatBox.innerHTML += `
    <div class="message bot">
      <b>Bot:</b> ${data.answer}
    </div>
  `;

  chatBox.scrollTop = chatBox.scrollHeight;
}