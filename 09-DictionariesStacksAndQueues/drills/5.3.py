translations = {
   'computer': 'komputer',
   'mouse': 'myszka',
   'keyboard': 'klawiatura',
   'printer': 'drukarka'
}

word = input("Enter a word in english: ")

if word in translations.keys():
  print(f"{word}: {translations[word]}")
else:
  print("Translation of this word in unavaliable")