arr = [[1,3,4,6,5],[6,7,8,3,1],[2,6,8,0,2]]

for row in arr:
  for number in row:
    print(number, end=" ")
  print()

for i in range(len(arr)):
  arr[i][0], arr[i][-1] = arr[i][-1], arr[i][0]
print()

for row in arr:
  for number in row:
    print(number, end=" ")
  print()
