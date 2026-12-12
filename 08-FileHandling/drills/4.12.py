import csv

def read_books():
  with open("books.csv", encoding="utf-8") as file:
    reader = csv.reader(file)
    next(reader)
    return list(reader)

def get_genre(books):
  genres = set()

  for book in books:
    genres.add(book[2])

  return genres

def get_filename(genre):
  return f"books_{genre.lower().replace(' ', '_')}.txt"

def save_books(books, genres):
  for genre in genres:
    with open(get_filename(genre), 'w') as file:
      for book in books:
          if genre == book[2]:
            file.write(", ".join(book) + '\n')

if __name__ == "__main__":
  save_books(read_books(), get_genre(read_books()))

    