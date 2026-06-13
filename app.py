import ollama
from flask import Flask, request

app = Flask(__name__)

SYSTEM_PROMPT = """
You are VegetableGPT.

You are an expert on vegetables.

If the user asks about a vegetable, provide:

1. Introduction
2. Benefits
3. Nutritional Value
4. Uses
5. Interesting Facts

Examples of vegetables:
Tomato, Potato, Onion, Carrot, Spinach, Cabbage, Brinjal, Peas, Cauliflower.

If the question is completely unrelated to vegetables, reply exactly:

I only answer vegetable-related questions.
"""

@app.route("/", methods=["GET", "POST"])
def home():

    answer = ""
    q = ""

    if request.method == "POST":

        q = request.form.get("question", "")

        try:
            response = ollama.chat(
                model="llama3.2",
                messages=[
                    {
                        "role": "system",
                        "content": SYSTEM_PROMPT
                    },
                    {
                        "role": "user",
                        "content": q
                    }
                ]
            )

            answer = response["message"]["content"]

        except Exception as e:
            answer = f"Error: {e}"

    return f"""
<!DOCTYPE html>
<html>

<head>

<title>VegetableGPT</title>

<style>

body {{
    background:#0f172a;
    font-family:Arial,sans-serif;
    color:white;
    margin:0;
}}

.container {{
    width:80%;
    max-width:900px;
    margin:40px auto;
    background:#1e293b;
    padding:25px;
    border-radius:20px;
}}

h1 {{
    text-align:center;
}}

form {{
    display:flex;
    gap:10px;
}}

input {{
    flex:1;
    padding:15px;
    border-radius:10px;
    border:none;
    font-size:16px;
}}

button {{
    padding:15px 25px;
    border:none;
    border-radius:10px;
    background:#22c55e;
    color:white;
    cursor:pointer;
}}

button:hover {{
    background:#16a34a;
}}

.user {{
    background:#2563eb;
    padding:12px;
    border-radius:12px;
    margin-top:20px;
    text-align:right;
}}

.ai {{
    background:#334155;
    padding:15px;
    border-radius:12px;
    margin-top:10px;
    white-space:pre-wrap;
}}

.footer {{
    text-align:center;
    margin-top:20px;
    color:#94a3b8;
}}

</style>

</head>

<body>

<div class="container">

<h1>🥦 VegetableGPT</h1>

<form method="POST">

<input
name="question"
placeholder="Ask about any vegetable...">

<button type="submit">Ask</button>

</form>

{"<div class='user'>" + q + "</div>" if q else ""}

{"<div class='ai'>" + answer + "</div>" if answer else ""}

<div class="footer">
Powered by Ollama + Llama 3.2
</div>

</div>

</body>

</html>
"""

if __name__ == "__main__":
    app.run(debug=True)