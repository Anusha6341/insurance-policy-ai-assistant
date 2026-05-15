from flask import Flask, request, jsonify
from openai import OpenAI
from dotenv import load_dotenv
from prompt import SYSTEM_PROMPT
from FAQ import FAQS
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

app = Flask(__name__)

def retrieve_context(question):
    for faq in FAQS:
        if faq["question"].lower() in question.lower():
            return faq["answer"]
    return "No specific context found. Answer may vary by policy."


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


@app.route("/explain", methods=["POST"])
def explain():
    
    data = request.get_json(silent=True)
    if not data or "question" not in data:
        return jsonify({"error": "JSON body must include 'question'"}), 400

    question = data["question"]

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT + "\n\n" + retrieve_context(question),
                },
                {"role": "user", "content": question},
            ],
        )
        answer = response.choices[0].message.content
        return jsonify({"answer": answer})
    except Exception as exc:
        print(f"OpenAI error: {exc}")
        return jsonify({"error": str(exc)}), 500

if __name__ == "__main__":
    # debug=False avoids Werkzeug's debugger conflicting with VS Code debugpy
    app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False)