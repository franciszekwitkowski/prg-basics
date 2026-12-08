def f(number):
  number = str(number)
  total = 0
  for digit in number:
    if number.count(digit) > 1:
      total += int(digit)
  return total

if __name__ == "__main__":
  print(f(513553007))
  print(f(1207))