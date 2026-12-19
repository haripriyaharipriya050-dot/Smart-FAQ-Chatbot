
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

faq_data = pd.read_csv("faqs.csv")

questions = faq_data["question"].tolist()

vectorizer = TfidfVectorizer(
    lowercase=True,
    stop_words="english",
    ngram_range=(1, 2)
)

faq_vectors = vectorizer.fit_transform(questions)


def get_answer(user_question):

    user_vector = vectorizer.transform([user_question])

    similarities = cosine_similarity(
        user_vector,
        faq_vectors
    )[0]

    best_index = similarities.argmax()
    confidence = similarities[best_index]

    if confidence >= 0.30:

        return {
            "answer": faq_data.iloc[best_index]["answer"],
            "confidence": round(float(confidence) * 100, 2),
            "status": "answered"
        }

    return {
        "answer": "Connecting you to human support.",
        "confidence": round(float(confidence) * 100, 2),
        "status": "escalated"
    }
