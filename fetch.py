import requests

response = requests.get("https://official-joke-api.appspot.com/random_joke")

print(response.status_code)

if response.status_code == 200:
    data = response.json()
    print(data)
    print(data["setup"])
    print(data["punchline"])
else:
    print("SERVER RETURNED: " + str(response.status_code))
    print("CANNOT PARSE RESPONSE")
