def in_range(number):
  if number in range (2, 15 + 1):
    return True
  else:
    return False


if __name__ == "__main__":
  number = int(input("Number: "))
  if in_range(number):
    print(f"Number {number} in the range <2,15>: Yes")
  else:
    print(f"Number {number} in the range <2,15>: No")