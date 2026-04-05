from flask import Flask, render_template, request
import pandas as pd
import numpy as np
import os
import re
import smtplib
from email.message import EmailMessage

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

EMAIL_REGEX = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"


def send_email(receiver_email, file_path):
    sender_email = "ssharma5_be23@thapar.edu"
    sender_password = "jkoxeqlpklromzyq"   # Gmail App Password

    msg = EmailMessage()
    msg["Subject"] = "TOPSIS Result File"
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg.set_content("Please find attached the TOPSIS result file.")

    with open(file_path, "rb") as f:
        file_data = f.read()
        file_name = os.path.basename(file_path)

    msg.add_attachment(
        file_data,
        maintype="application",
        subtype="octet-stream",
        filename=file_name
    )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, sender_password)
        server.send_message(msg)


@app.route("/", methods=["GET", "POST"])
def index():
    message = ""

    if request.method == "POST":
        file = request.files.get("file")
        weights_str = request.form.get("weights")
        impacts_str = request.form.get("impacts")
        email = request.form.get("email")

        # ---- Basic validation ----
        if not file or not weights_str or not impacts_str or not email:
            return render_template("index.html", message="All fields are required")

        if not re.match(EMAIL_REGEX, email):
            return render_template("index.html", message="Invalid email format")

        file_path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(file_path)

        # ---- Read CSV ----
        try:
            df = pd.read_csv(file_path)
        except:
            return render_template("index.html", message="Invalid CSV file")

        if df.shape[1] < 3:
            return render_template("index.html", message="CSV must contain at least 3 columns")

        data = df.iloc[:, 1:]

        try:
            data = data.astype(float)
        except:
            return render_template("index.html", message="2nd to last columns must be numeric")

        # ---- Parse weights ----
        try:
            weights = [float(w.strip()) for w in weights_str.split(",")]
        except:
            return render_template("index.html", message="Weights must be numeric & comma separated")

        # ---- Parse impacts ----
        impacts = [i.strip() for i in impacts_str.split(",")]

        if len(weights) != len(impacts) or len(weights) != data.shape[1]:
            return render_template(
                "index.html",
                message="Number of weights, impacts and numeric columns must be the same"
            )

        for imp in impacts:
            if imp not in ["+", "-"]:
                return render_template("index.html", message="Impacts must be either + or -")

        weights = np.array(weights)

        # ---------- TOPSIS ----------
        norm = np.sqrt((data ** 2).sum())
        normalized = data / norm
        weighted = normalized * weights

        ideal_best = []
        ideal_worst = []

        for i in range(len(impacts)):
            if impacts[i] == "+":
                ideal_best.append(weighted.iloc[:, i].max())
                ideal_worst.append(weighted.iloc[:, i].min())
            else:
                ideal_best.append(weighted.iloc[:, i].min())
                ideal_worst.append(weighted.iloc[:, i].max())

        ideal_best = np.array(ideal_best)
        ideal_worst = np.array(ideal_worst)

        dist_best = np.sqrt(((weighted - ideal_best) ** 2).sum(axis=1))
        dist_worst = np.sqrt(((weighted - ideal_worst) ** 2).sum(axis=1))

        score = dist_worst / (dist_best + dist_worst)

        df["Topsis Score"] = score
        df["Rank"] = df["Topsis Score"].rank(ascending=False, method="dense").astype(int)

        output_file = os.path.join(OUTPUT_FOLDER, "topsis_result.csv")
        df.to_csv(output_file, index=False)

        # ---- Send email ----
        try:
            send_email(email, output_file)
        except Exception as e:
            return render_template("index.html", message=f"Email failed: {e}")

        message = "TOPSIS result sent successfully to your email"

    return render_template("index.html", message=message)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

