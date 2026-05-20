from flask import Flask, request, jsonify
from openai import OpenAI
from dotenv import load_dotenv
from prompt import SYSTEM_PROMPT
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

    <form onsubmit="submitQuestion(event)">
      <label>
        Question:
        <input
            name="question"
            id="question"
            size="60"
            required>
      </label>

      <button type="submit">
        Explain
      </button>
    </form>

    <pre id="answer"></pre>

<script>

async function submitQuestion(e){

    e.preventDefault();

    const answerEl =
        document.getElementById(
            "answer"
        );

    answerEl.textContent =
        "Loading...";

    const question =
        document.getElementById(
            "question"
        ).value;

    try{

        const res =
            await fetch(
                "/explain",
                {
                    method:"POST",

                    headers:{
                        "Content-Type":
                        "application/json"
                    },

                    body:JSON.stringify({
                        question
                    })
                }
            );

        const data =
            await res.json();

        if(!res.ok){

            answerEl.textContent =
                data.error ||
                "Request failed";

            return;
        }

        let output =
            data.answer;

        if(
            data.sources &&
            data.sources.length > 0
        ){

            output +=
                "\\n\\nSources:\\n";

            output +=
                data.sources.join(
                    "\\n"
                );
        }

        answerEl.textContent =
            output;

    }
    catch(err){

        answerEl.textContent =
            "Error: "
            + err.message;
    }

    return false;
}

</script>
    """, 200, {
        "Content-Type":
        "text/html; charset=utf-8"
    }


@app.route(
    "/explain",
    methods=["POST"]
)
def explain():

    print("API reached")

    data = request.get_json()

    if not data or "question" not in data:

        return jsonify({
            "error":
            "Question missing"
        }),400


    question=data["question"]

    retrieved= retrieve_context(
            question
        )

    context="\\n\\n".join(

        [
            r["content"]

            for r in retrieved
        ]

    )

    sources=list(

        set(

            [
                r["source"]

                for r in retrieved
            ]

        )

    )

    user_prompt=f"""
Policy Context:

{context}

Customer Question:

{question}
"""

    response=(

        client.chat.completions.create(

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
                    user_prompt
                }

            ]
        )
    )

    answer=(
        response
        .choices[0]
        .message.content
    )

    return jsonify({

        "answer":
        answer,

        "sources":
        sources

    })


if __name__=="__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True,
        use_reloader=False
    )