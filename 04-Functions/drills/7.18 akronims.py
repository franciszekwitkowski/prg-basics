def f (sentence):
  result = ""
  akronims = sentence.split()
  for word in akronims:
    result += word
  return result

if __name__ == "__main__":
  print(f("integrated development environment"))