arr = ["Genowefa", "Onufry", "Celestyna", "Alojzy", "Pankracy"]
print("Names: ", arr)

longest_name = arr[0]

for i in arr:
  if len(i) > len(longest_name):
    longest_name = i

print("Longest name:", longest_name)