# Spam Detection System

A Django web app that classifies an email as **Spam** or **Not Spam** and shows the probability.

## 🛠️ Technologies Used
- Python, Django 6.0.3
- scikit-learn (TF-IDF + Logistic Regression), pandas
- HTML, CSS, Bootstrap

## ⚙️ How It Works
1. Email text is cleaned (lowercase, URLs and numbers replaced, symbols removed)
2. TF-IDF converts text into features (1–3 grams, 8000 features)
3. Logistic Regression is trained with balanced class weights
4. The saved model predicts new emails in the web app

## ▶️ Run Project

### 1. Setup (Windows)
```bash
cd Hello
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
```

### 2. Create a `.env` file next to `manage.py`
```env
SECRET_KEY='your-secret-key'
DEBUG=True
```

### 3. Start the server
```bash
python manage.py runserver
```
Open http://127.0.0.1:8000/ and click **Try Spam Checker**

To retrain the model: `python home/ml_model.py`

## 🚀 Future Work
- Add SMS spam detection by training on SMS data
- Add link / phishing detection using URL features