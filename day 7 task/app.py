
from flask import Flask, render_template, request
from faq_reader import read_faq
from pathlib import Path

app = Flask(__name__)

FAQ_PATH = Path(__file__).parent / "data" / "faq.md"

@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    answer = ""

    if request.method == "POST":
        question = request.form.get("question", "").strip()

        sections = read_faq(FAQ_PATH)

        for section in sections:
            title = section["title"].lower()

            if "library" in question.lower() and "timing" in title:
                answer = section["text"]
                break

            elif "fine" in question.lower() and "fines" in title:
                answer = section["text"]
                break

            elif "attendance" in question.lower() and "attendance" in title:
                answer = section["text"]
                break

            elif "hall ticket" in question.lower() and "hall ticket" in title:
                answer = section["text"]
                break

            elif "bus pass" in question.lower() and "bus pass" in title:
                answer = section["text"]
                break

            elif "hostel" in question.lower() and "hostel" in title:
                answer = section["text"]
                break

            elif "bonafide" in question.lower() and "bonafide" in title:
                answer = section["text"]
                break

        if not answer and question:
            answer = "Sorry, I don't know the answer to this question."

    return render_template(
        "index.html",
        question=question,
        answer=answer
    )

if __name__ == "__main__":
    app.run(debug=True)
