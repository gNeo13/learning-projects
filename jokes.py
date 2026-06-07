import requests
import json

response = requests.get("https://official-joke-api.appspot.com/random_joke")

print(response.status_code)

jokes = {}

try:
    with open("jokes.json", "r") as file:
        existing = [json.loads(line) for line in file]
except FileNotFoundError:
    existing = []

print(len(existing))

if response.status_code == 200:
    data = response.json()
    print(data)
else:
    print("SERVER RETURNED: " + str(response.status_code))
    print("CANNOT PARSE RESPONSE")

existing_ids = [joke["id"] for joke in existing]

if data["id"] not in existing_ids:
    with open("jokes.json", "a") as file:
        json.dump(data, file)
        file.write("\n")
    print("NEW JOKE SAVED.")
else:
    print("ALREADY HAVE THIS ONE. SKIPPING.")



    
