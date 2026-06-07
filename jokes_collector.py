import requests
import json


class JokeCollection:
    def __init__(self):
        self.jokes = []
        self.load()

    def load(self):
        try:
            with open("jokes2.json", "r") as file:
                for line in file:
                    self.jokes.append(json.loads(line))
        except FileNotFoundError:
            pass

    def save(self):
        with open("jokes2.json", "w") as file:
            for joke in self.jokes:
                json.dump(joke, file)
                file.write("\n")

    def add(self, joke):
        existing_ids = [j["id"] for j in self.jokes]
        if joke["id"] not in existing_ids:
            self.jokes.append(joke)
            self.save()
            print("NEW JOKE SAVED.")
        else:
            print("ALREADY HAVE THIS ONE. SKIPPING.")

    def count(self):
        return len(self.jokes)


collection = JokeCollection()

response = requests.get("https://official-joke-api.appspot.com/random_joke")
if response.status_code == 200:
    joke = response.json()
    collection.add(joke)

print(f"TOTAL JOKES: {collection.count()}")
