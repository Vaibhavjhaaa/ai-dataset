from flask import Flask, render_template, request
import pandas as pd
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    file = request.files["file"]

    if file.filename == "":
        return "No file selected"

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    df = pd.read_csv(filepath)

    rows, columns = df.shape
    missing_values = df.isnull().sum().sum()

    return render_template(
        "result.html",
        rows=rows,
        columns=columns,
        missing_values=missing_values
    )


if __name__ == "__main__":
    app.run(debug=True)