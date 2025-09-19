from flask import Flask, render_template, request, redirect, url_for
import json, random

app = Flask(__name__)

# Cargar chistes desde JSON
def load_jokes():
    with open("jokes.json", "r", encoding="utf-8") as f:
        return json.load(f)

@app.route("/")
def home():
    jokes = load_jokes()
    joke = random.choice(jokes)
    image_url = "https://picsum.photos/400/200?random=" + str(random.randint(1,10000))
    return render_template("index.html", joke=joke, image=image_url)

@app.route("/next")
def next_joke():
    return redirect(url_for("home"))

@app.route("/help")
def help():
    return render_template("help.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

