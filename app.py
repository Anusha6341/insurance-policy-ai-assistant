from flask import Flask, request, jsonify
from openai import OpenAI
from dotenv import load_dotenv
from prompt import SYSTEM_PROMPT
from agent import run_agent
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv(
        "OPENAI_API_KEY"
    )
)

app = Flask(__name__)


@app.route("/")
def index():

    html = r"""
<!DOCTYPE html>

<html>

<head>

<title>
Policy Assistant
</title>

</head>


<body>

<h1>
Policy Explanation Assistant (Agentic RAG)
</h1>


<form id="askForm">

<label>
Question:
</label>


<input
    type="text"
    id="question"
    size="60"
    required
>


<button type="submit">

Ask

</button>

</form>

<br>

<div id="answer"></div>


<script>

document
.getElementById(
    "askForm"
)
.addEventListener(
    "submit",

    submitQuestion
);


async function submitQuestion(e){

    e.preventDefault();


    const answerEl=

        document.getElementById(
            "answer"
        );


    answerEl.innerHTML=
        "Loading...";


    const question=

        document.getElementById(
            "question"
        ).value;


    try{


        const response=

            await fetch(
                "/explain",
                {

                    method:"POST",

                    headers:{

                        "Content-Type":
                        "application/json"

                    },

                    body:JSON.stringify({

                        question:question

                    })

                }

            );


        const data=

            await response.json();


        console.log(data);


        let sourcesHtml=

            "<li>No sources</li>";


        if(

            data.sources &&

            data.sources.length>0

        ){

            sourcesHtml=

                data.sources

                .map(

                    s=>`<li>${s}</li>`

                )

                .join("");

        }


        answerEl.innerHTML=`

        <h3>Answer</h3>

        <ul>

        <li>

        ${data.answer || "No answer"}

        </li>

        </ul>


        <h3>Tool Used</h3>

        <ul>

        <li>

        ${data.tool_used || "none"}

        </li>

        </ul>


        <h3>Sources</h3>

        <ul>

        ${sourcesHtml}

        </ul>

        `;


    }

    catch(err){

        console.error(
            err
        );


        answerEl.innerHTML=

        `<h3>Error</h3>

        <ul>

        <li>

        ${err.message}

        </li>

        </ul>`;

    }

}

</script>


</body>

</html>

"""

    return html,200,{

        "Content-Type":
        "text/html; charset=utf-8"

    }



@app.route(
    "/explain",
    methods=["POST"]
)
def explain():

    print(
        "Agent API reached"
    )


    data=request.get_json()


    if(

        not data or

        "question"
        not in data

    ):

        return jsonify({

            "error":
            "Question missing"

        }),400


    question= data["question"]


    tool_result= run_agent(
            question
        )


    tool_name=tool_result[
            "tool"
        ]


    tool_data= tool_result[
            "result"
        ]


    sources=[]


    if isinstance(
        tool_data,
        list
    ):


        context="\n\n".join(

            [

                d["content"]

                for d in tool_data

            ]

        )


        sources=list(

            set(

                [

                    d.get(
                        "source",
                        "unknown"
                    )

                    for d in tool_data

                ]

            )

        )

    else:

        context= str(
                tool_data
            )


    user_prompt=f"""

Tool Used:

{tool_name}


Tool Output:

{context}


Customer Question:

{question}

"""


    response=(

        client
        .chat
        .completions
        .create(

            model=
            "gpt-4.1-mini",

            messages=[

                {

                    "role":
                    "system",

                    "content":
                    SYSTEM_PROMPT

                },

                {

                    "role":
                    "user",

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

        "tool_used":
        tool_name,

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