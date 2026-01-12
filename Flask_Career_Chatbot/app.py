from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    career = ""
    if request.method == "POST":
        interest = request.form["interest"]

        if interest == "tech":
            career = "Software Engineer / Data Analyst"
        elif interest == "medical":
            career = "Doctor / Biotechnologist"
        elif interest == "business":
            career = "Manager / Entrepreneur"
        elif interest == "arts":
            career = "Designer / Animator"
        else:
            career = "Civil Services / Defense"

    return render_template("index.html", career=career)

if __name__ == "__main__":
    app.run(debug=True)
