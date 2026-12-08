def unique(array):
  box = []
  repeat = []
  unique = []
  for i in array:
    if not i in box:
      box.append(i)
    elif i in box: 
      repeat.append(i)
  for i in array:
    if not i in repeat:
      unique.append(i)
  return unique

def unique2(array):
  unique = []
  for i in array:
    if array.count(i) == 1:
      unique.append(i)
  return unique

if __name__ == "__main__":
  arr = [2, 3, 2, 5, 8, 1, 9, 8]
  print(arr)
  print(unique(arr))
  print(unique2(arr))