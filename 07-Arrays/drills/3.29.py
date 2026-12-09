def create_2d_arr(x,y):
  result = []
  for i in range(x):
    result.append([0] * y)
  return result

arr = create_2d_arr(3,5)

for row in arr:
  print(row)