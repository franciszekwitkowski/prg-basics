arr = [[-38, 19], [5,40],[-7,11],[29,16]]


biggest = arr[0][0]
smallest = arr[0][0]
big_location = ""
small_location = ""

for i in range(len(arr)):
  for j in range(len(arr[i])):
    if arr[i][j] >= biggest:
      biggest = arr[i][j]
      big_location = f"row: {i}, column {j}"
    if arr[i][j] <= smallest:
      smallest = arr[i][j]
      small_location = f"row: {i}, column {j}"


print(biggest, big_location)
print(smallest, small_location)

