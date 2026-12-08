def letter_checker(text, letter):
  count = 0
  for i in text:
      if i == letter:
        count += 1
      else: 
        continue
  return count


if __name__ == "__main__":
  text = "You never get a second chance to make a first impression"
  letter = "e"
  print(f"the number of letter \"{letter}\": ", letter_checker(text, letter))

