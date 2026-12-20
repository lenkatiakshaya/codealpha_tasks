
from flask import Flask, render_template, request, jsonify
import json
import os
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# Load FAQ database
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "faqs.json"), "r", encoding="utf-8") as f:
    faqs = json.load(f)

# Store questions, answers and categories
questions = []
answers = []
categories = []

for faq in faqs:
    for question in faq["questions"]:
        questions.append(question)
        answers.append(faq["answer"])
        categories.append(faq["category"])

# Word-based model
word_model = TfidfVectorizer(
    lowercase=True,
    ngram_range=(1, 2),
    sublinear_tf=True,
    stop_words="english"
)

# Character-based model
char_model = TfidfVectorizer(
    lowercase=True,
    analyzer="char_wb",
    ngram_range=(3, 5)
)

word_vectors = word_model.fit_transform(questions)
char_vectors = char_model.fit_transform(questions)


def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return " ".join(text.split())


def get_answer(user_question):

    user_question = clean_text(user_question)

    if not user_question:
        return "Please enter a question."

    # Transform question
    word_input = word_model.transform([user_question])
    char_input = char_model.transform([user_question])

    # Calculate similarity
    word_scores = cosine_similarity(
        word_input, word_vectors
    )[0]

    char_scores = cosine_similarity(
        char_input, char_vectors
    )[0]

    scores = (0.85 * word_scores) + (0.15 * char_scores)

    # Rank FAQ matches
    ranked = scores.argsort()[::-1]

    print("\nQUESTION:", user_question)
    print("TOP MATCHES:")

    for index in ranked[:3]:
        print(
            questions[index],
            "| Category:", categories[index],
            "| Score:", round(float(scores[index]), 3)
        )

    best_index = ranked[0]
    best_score = float(scores[best_index])

    # Reject weak matches
    if best_score < 0.28:
        return (
            "I couldn't find a reliable answer in the hospital FAQ "
            "database. Please try asking about a specific hospital service."
        )

    # Avoid uncertain matches between different categories
    if len(ranked) > 1:
        second_index = ranked[1]
        second_score = float(scores[second_index])

        if (
            best_score < 0.40
            and categories[best_index] != categories[second_index]
            and best_score - second_score < 0.035
        ):
            return (
                "Could you please provide a little more detail "
                "so I can identify the correct hospital service?"
            )

    return answers[best_index]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True) or {}
    question = data.get("message", "")

    if not isinstance(question, str):
        return jsonify({"answer": "Invalid question."}), 400

    if len(question) > 500:
        return jsonify({"answer": "Please shorten your question."}), 400

    return jsonify({"answer": get_answer(question)})


if __name__ == "__main__":
    app.run(debug=True)
