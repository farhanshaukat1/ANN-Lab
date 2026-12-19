# Banknote Authentication using ANN (Flask Web App)

A simple Flask web application that predicts whether a banknote is **Genuine** or **Forged** using an Artificial Neural Network (ANN).

- **Course:** Artificial Intelligence (AI) Lab, Lab Task 5
- **Dataset:** [Banknote Authentication, UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/267/banknote+authentication)
- **Problem type:** Binary classification
- **Records:** 1,372 | **Features:** 4 numeric | **Target:** `class` (0 = Genuine, 1 = Forged)

## Features

| Feature | Meaning |
|---|---|
| Variance | Variance of the wavelet-transformed image |
| Skewness | Skewness of the wavelet-transformed image |
| Curtosis | Curtosis of the wavelet-transformed image |
| Entropy | Entropy of the image |

## Model

- Preprocessing: StandardScaler (fitted on training data only)
- ANN: `MLPClassifier` with hidden layers (16, 8), ReLU activation, Adam optimizer
- Output: probability of Forged. Probability >= 0.5 means **Forged**, otherwise **Genuine**

## Project Structure

```
banknote_flask_app/
├── app.py               # Flask application
├── requirements.txt     # Python dependencies
├── README.md
├── .gitignore
├── model/
│   ├── banknote_ann.joblib   # Trained ANN
│   └── scaler.joblib         # Saved StandardScaler
├── templates/
│   ├── index.html       # Home page + form
│   └── result.html      # Prediction result page
└── static/
    └── style.css
```

## How to Run

```bash
cd banknote_flask_app
python -m venv venv
venv\Scripts\activate           # Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open **http://127.0.0.1:5000** in your browser.

## How Prediction Works

1. The user enters 4 values in the HTML form.
2. Flask validates them (empty or non-numeric values show a clear error message).
3. Values are arranged in the same order as training: variance, skewness, curtosis, entropy.
4. The saved scaler transforms the values (same scaling as training).
5. The ANN outputs the probability of Forged.
6. The result page shows the predicted class and both probabilities.

## Sample Inputs

| Variance | Skewness | Curtosis | Entropy | Expected |
|---|---|---|---|---|
| 3.6216 | 8.6661 | -2.8073 | -0.44699 | Genuine |
| -1.3971 | 3.3191 | -1.3927 | -1.9948 | Forged |

## Dataset Citation

Lohweg, V. (2012). Banknote Authentication [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C55P57

## Note

This project is for educational purposes. It contains no passwords, API keys, or private data.
