def convert_to_1d(m):
  array = []

  for row in m:
    array.extend(row)

  return array

if __name__ == "__main__":
    m1 = [[2, 3],
          [1, 5]]

    m2 = [[5, 0, 3, 7, 5],
          [9, 0, 9, 1, 2]]

    m3 = [[2, 1],
          [3, 5],
          [7, 4],
          [2, 6]]

    print(convert_to_1d(m1))
    print(convert_to_1d(m2))
    print(convert_to_1d(m3))