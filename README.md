<<<<<<< HEAD
# Spam Detection System

A Django web app that classifies a message as **Spam** or **Not Spam** and shows the probability.

## Tech Stack
- Python, Django 6.0.3
- scikit-learn (TF-IDF + Logistic Regression), pandas
- HTML, CSS, Bootstrap

## How It Works
1. Training text is cleaned (lowercase, URLs and numbers replaced, symbols removed)
2. TF-IDF converts text into features (1–3 grams, 8000 features)
3. Logistic Regression is trained with balanced class weights
4. The saved model predicts new messages in the web app


## Setup (Windows)
```
cd Hello
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
```

Create a `.env` file next to `manage.py`:
```
SECRET_KEY='your-secret-key'
DEBUG=True
```

Run the app:
```
python manage.py runserver
```
Open http://127.0.0.1:8000/checker/

To retrain the model: `python home/ml_model.py`

## Future Work
- Add SMS spam detection by training on SMS data
- Add link / phishing detection using URL features
=======
# Spam_detection_system
Spam Detection System using Django, Python, and Machine Learning for detecting spam sms, emails, and suspicious URLs.

## 📌 Features
- Detect spam messages
- Analyze suspicious links
- Check email content
- User-friendly interface
- Fast prediction system

## 🛠️ Technologies Used
- Python
- Django
- HTML
- CSS
- JavaScript
- Machine Learning
  
  ## ▶️ Run Project
python manage.py runserver
>>>>>>> 0510555bd10670268a26755e1af46783eb122f79
