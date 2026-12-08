arr = [15, 8, 31, 47, 2, 19]

existed = "" 
reverse = ""

for cell in arr:
  existed += f"{cell} "

for cell in reversed(arr):
  reverse += f"{cell} "

print(existed)
print(reverse)