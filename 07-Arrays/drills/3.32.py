arr = [[2,3,4,6,5],[6,7,8,3,1],[2,6,8,0,2]]

for row in arr:
  for number in row:
    print(number, end=" ")
  print()

arr[0], arr[2] = arr[2], arr[0]

print()

for row in arr:
  for number in row:
    print(number, end=" ")
  print()