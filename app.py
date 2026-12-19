
from flask import Flask, render_template, request, jsonify
from chatbot import get_answer

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    user_question = data.get("question", "").strip()

    if not user_question:
        return jsonify({
            "error": "Please enter a question."
        }), 400

    result = get_answer(user_question)

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
