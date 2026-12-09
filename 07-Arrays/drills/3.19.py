number = float(input("Number: "))
array = [7,9,2,4,5,6]
greater_array = []
for i in array:
  if i > number:
    greater_array.append(i)

print(greater_array)