import os
import math
import joblib
import numpy as np
from flask import Flask, render_template, request, redirect, url_for

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__)

# Load the saved ANN and the scaler used during training
model = joblib.load(os.path.join(BASE_DIR, "model", "banknote_ann.joblib"))
scaler = joblib.load(os.path.join(BASE_DIR, "model", "scaler.joblib"))

# Same feature ORDER as training
FEATURES = [
    ("variance", "Variance", "e.g. 3.6216"),
    ("skewness", "Skewness", "e.g. 8.6661"),
    ("curtosis", "Curtosis", "e.g. -2.8073"),
    ("entropy", "Entropy", "e.g. -0.44699"),
]


def parse_inputs(form):
    # Validate form values. Returns (values_dict, errors_list).
    values, errors = {}, []
    for name, label, _ in FEATURES:
        raw = form.get(name, "").strip()
        if raw == "":
            errors.append(f"{label} is required.")
            continue
        try:
            num = float(raw)
        except ValueError:
            errors.append(f"{label} must be a number (you entered '{raw}').")
            continue
        if math.isnan(num) or math.isinf(num):
            errors.append(f"{label} must be a finite number.")
            continue
        values[name] = num
    return values, errors


@app.route("/")
def index():
    return render_template("index.html", features=FEATURES, errors=[], old={})


@app.route("/predict", methods=["GET", "POST"])
def predict():
    if request.method == "GET":
        return redirect(url_for("index"))

    values, errors = parse_inputs(request.form)
    if errors:
        return render_template("index.html", features=FEATURES, errors=errors,
                               old=request.form), 400

    # 1) same feature order  2) same scaling  3) ANN prediction
    x = np.array([[values[name] for name, _, _ in FEATURES]], dtype=float)
    x_scaled = scaler.transform(x)
    prob_forged = float(model.predict_proba(x_scaled)[0][1])
    prob_genuine = 1.0 - prob_forged
    label = "Forged" if prob_forged >= 0.5 else "Genuine"

    return render_template(
        "result.html",
        label=label,
        prob_forged=round(prob_forged * 100, 2),
        prob_genuine=round(prob_genuine * 100, 2),
        inputs=[(lbl, values[name]) for name, lbl, _ in FEATURES],
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
