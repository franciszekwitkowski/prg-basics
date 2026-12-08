matrix = [
   [0,0,0],
   [0,0,0],
   [0,0,0]
]

for i in range (3):
  matrix[i][i] = 1

for row in matrix:
  for cell in row:
    print(cell, end=" ")
  print()