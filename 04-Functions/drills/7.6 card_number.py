def hide(card_number):
  return card_number[:2] + "*" * 10 + card_number[-4:]



if __name__ == "__main__":
  card_number = str(1111111111111111)
  print(hide(card_number))