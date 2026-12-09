text ="An apple a day keeps the doctor away"

def count_words(text):
  return len(text.split())

def length_orderd(text):
  return sorted(text.split(), key=len, reverse=True)

def alphabetically_orderd(text):
  return sorted(text.split(), key=str.lower)

if __name__ == "__main__":
    print("Text:", text)
    print("Number of words:", count_words(text))
    print("Words from the longest:", ",".join(length_orderd(text)))
    print("Words ordered alphabetically:", ",".join(alphabetically_orderd(text)))