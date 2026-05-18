from flask import Flask, request, jsonify
from openai import OpenAI
from dotenv import load_dotenv
from prompt import SYSTEM_PROMPT
from FAQ import FAQS
from vector_store import retrieve_context
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

app = Flask(__name__)

@app.route("/")
def index():
    return """
    <h1>Policy Explanation Assistant</h1>
    <p>POST JSON to <code>/explain</code> with a <code>question</code> field.</p>
    <form action="/explain" method="post" onsubmit="return submitQuestion(event)">
      <label>Question: <input name="question" id="question" size="60" required></label>
      <button type="submit">Explain</button>
    </form>
    <pre id="answer"></pre>
    <script>
    async function submitQuestion(e) {
      e.preventDefault();
      const answerEl = document.getElementById("answer");
      answerEl.textContent = "Loading...";
      const question = document.getElementById("question").value;
      try {
        const res = await fetch("/explain", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ question })
        });
        const data = await res.json();
        if (!res.ok) {
          answerEl.textContent = data.error || "Request failed";
          return;
        }
        answerEl.textContent = data.answer;
      } catch (err) {
        answerEl.textContent = "Error: " + err.message;
      }
    }
    </script>
    """, 200, {"Content-Type": "text/html; charset=utf-8"}


@app.route("/explain",methods=["POST"])
def explain():

    data=request.json

    question=data["question"]

    context=retrieve_context(
        question
    )

    prompt=f"""
Insurance Context:

{context}

Customer Question:

{question}
"""

    response=client.chat.completions.create(

        model="gpt-4.1-mini",

        messages=[

            {
                "role":"system",
                "content":
                SYSTEM_PROMPT
            },

            {
                "role":"user",
                "content":
                prompt
            }

        ]
    )

    return jsonify({

        "answer":
        response.choices[0]
        .message.content,

        "retrieved_context":
        context

    })


if __name__ == "__main__":
    # debug=False: Werkzeug debugger conflicts with VS Code; use F5 + breakpoints instead
    app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False)