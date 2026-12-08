arr = [15, 8, 31, 47, 2, 19]
print(arr)

sum = 0
count = 0

while count < 6:
  sum += arr[count]
  count += 1

print(sum / len(arr))