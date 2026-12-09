arr = [7,9,2,4,5,6]

separr = []

for i in arr:
  if i%2 == 0:
    separr.append(i)

for i in arr:
  if i%2 != 0:
    separr.append(i)

print(separr)