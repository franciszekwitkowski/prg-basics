import json

book = {
  "title": "Billy Summers",
  "author": "Stephen King",
  "genre": "crime thriller",
  "year": 2021,
  "ISBN-10": "3453273591"
}

with open("favourite.json", "w", encoding="utf-8") as file:
  json.dump(book, file, indent=4)