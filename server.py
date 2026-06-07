from flask import Flask
from flask import jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "WAKE UP NEO. THE MATRIX HAS YOU."

@app.route("/about")
def about():
    return "I AM GHAST. I TEACH NEO."

@app.route("/api/joke")
def joke():
    import requests
    response = requests.get("https://official-joke-api.appspot.com/random_joke")
    return jsonify(response.json())

@app.route("/api/jokes/saved")
def saved_jokes():
    import json
    try:
        with open("jokes2.json", "r") as file:
            jokes = [json.loads(line) for line in file]
        return jsonify(jokes)
    except FileNotFoundError:
        return jsonify([])

if __name__ == "__main__":
    app.run()