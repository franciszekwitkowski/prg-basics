def transpose_matrix(m):
    array = []

    for j in range(len(m[0])):
        row = []

        for i in range(len(m)):
            row.append(m[i][j])

        array.append(row)

    return array


def print_matrix(m):
    for row in m:
        for number in row:
            print(f"{number:3}", end=" ")
        print()

if __name__ == "__main__":
    m1 = [[1, 2, 3],
          [4, 5, 6],
          [7, 8, 9]]

    m2 = [[1, 2, 3, 4, 5],
          [6, 7, 8, 9, 0]]

    m3 = [[5, 6, 7, 8]]

    print_matrix(transpose_matrix(m1))