
import json
from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

with open("faqs.json", "r", encoding="utf-8") as file:
    faqs = json.load(file)


questions = [faq["question"] for faq in faqs]

vectorizer = TfidfVectorizer(
    lowercase=True,
    stop_words="english"
)

faq_vectors = vectorizer.fit_transform(questions)



def chatbot(user_question):

    user_vector = vectorizer.transform([user_question])

    similarity_scores = cosine_similarity(
        user_vector,
        faq_vectors
    )

    best_match_index = similarity_scores.argmax()
    best_score = similarity_scores[0][best_match_index]

    if best_score < 0.15:
        return "Sorry, I couldn't understand your question. Please try again."

    return faqs[best_match_index]["answer"]



@app.route("/")
def home():
    return render_template("index.html")



@app.route("/faqs")
def get_faqs():
    return jsonify(faqs)



@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    user_question = data.get("message", "").strip()

    if not user_question:
        return jsonify({"answer": "Please enter a question."})

    response = chatbot(user_question)

    return jsonify({"answer": response})


if __name__ == "__main__":
    app.run(debug=True)
