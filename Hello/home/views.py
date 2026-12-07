import pickle
import os
from django.shortcuts import render
from home.utils import clean_text

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

# SAFE MODEL LOADING
model_path = os.path.join(BASE_DIR, "spam_model.pkl")
vectorizer_path = os.path.join(BASE_DIR, "vectorizer.pkl")

model = pickle.load(open(model_path, "rb"))
vectorizer = pickle.load(open(vectorizer_path, "rb"))


def index(request):
    return render(request, "index.html")


def checker(request):
    result = None
    probability = None
    message_text = ""
    error = None

    if request.method == "POST":
        message_text = request.POST.get("message", "").strip()

        # 🚨 EMPTY INPUT CHECK
        if not message_text:
            error = "⚠️ Please enter a message to check"

        else:
            try:
                # transform text
                data = vectorizer.transform([clean_text(message_text)])

                # prediction
                prediction = model.predict(data)[0]

                # probability (SAFE CHECK)
                if hasattr(model, "predict_proba"):
                    prob = model.predict_proba(data)[0]
                    spam_prob = round(prob[1] * 100, 2)
                    not_spam_prob = round(prob[0] * 100, 2)
                else:
                    spam_prob = None
                    not_spam_prob = None

                # result label
                result = "⚠ SPAM " if prediction == 1 else "NOT SPAM ✔️"

                probability = {
                    "spam": spam_prob,
                    "not_spam": not_spam_prob,
                    # "method": "Logistic Regression + TF-IDF"
                }

            except Exception as e:
                # 🚨 ANY MODEL ERROR HANDLING
                error = "⚠️ Something went wrong while processing message"

    return render(request, "checker.html", {
        "result": result,
        "probability": probability,
        "message_text": message_text,
        "error": error
    })


def contact(request):
    return render(request, "contact.html")