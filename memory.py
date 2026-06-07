import json

person = {
    "name": input("WHAT IS YOUR NAME: "),
    "city": input("WHAT CITY: ")
}

with open("people.json", "a") as file:
    json.dump(person, file)
    file.write("\n")

print("LOGGED.")

with open("people.json", "r") as file:
    for line in file:
        person = json.loads(line)
        print(person["name"] + " IS FROM " + person["city"])

