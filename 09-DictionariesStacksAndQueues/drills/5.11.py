import json

with open("voting.json", encoding="utf-8") as file:
  votes = json.load(file)

person_name = input("Name of the person you are voting for: ")

if person_name in votes:
  votes[person_name] += 1
else:
  votes[person_name] = 1

with open("voting.json", "w", encoding="utf-8") as file:
  json.dump(votes, file, indent=1, ensure_ascii=False)






'''
Funkcja	Działanie
json.load()	Odczytuje JSON z pliku
json.dump()	Zapisuje dane do pliku JSON
json.loads()	Zamienia tekst JSON na obiekt Pythona
json.dumps()	Zamienia obiekt Pythona na tekst JSON

'''