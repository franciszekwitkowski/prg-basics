def identity_matrix(n):
  arr = [[0] * n]

  for i in range(n-1):
    arr.append([0] * n) 

  for i in range(n):
    arr[i][i] = 1

  return arr

def print_matrix(matrix):
  
  for row in matrix:
    for cell in row:
      print(cell, end=" ")
    print()


if __name__ == "__main__":
  print_matrix(identity_matrix(3))
  print()
  print_matrix(identity_matrix(5))
  print()
  print_matrix(identity_matrix(8))