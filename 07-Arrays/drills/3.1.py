arr = [34,7,19,4,21,8]

r =  0
sum = 0

while r < 6:
  if arr[r] %2 == 0:
    sum += arr[r]
  r += 1

print(sum)
