def BubbleSort(array):
  n = len(array)
  for i in range(n):
    for j in range(n-(i+1)):
      if array[j] > array[j+1]:
        array[j], array[j+1] = array[j+1], array[j]
  result = array
  return result
  
def second_largest(array):
  sorted = BubbleSort(array)
  return sorted[:-2]

def suma(array):
  sorted = BubbleSort(array)
  sum = sorted[-1] - sorted[0]
  return sorted

def median(array):
  sorted = BubbleSort(array)
  n = len(array)
  median = 0
  if n%2 != 0:
    median = sorted[n // 2]
  else:
    median = (array[n // 2 - 1] + array[n // 2]) / 2
  return median

def small_array(array):
  sorted = BubbleSort(array)
  small = []
  small.append(sorted[0])
  small.append(sorted[-1])
  return small

def separated_array(array):
  separation = ""
  for i in array:
    separation += str(i) + "-"
  return separation


if __name__ == "__main__":
    array = [7, 2, 9, 4, 1, 5]

    print("Array:", array)
    print("Bubble Sort:", BubbleSort(array.copy()))
    print("Second largest:", second_largest(array.copy()))
    print("Difference:", suma(array.copy()))
    print("Median:", median(array.copy()))
    print("Smallest and largest:", small_array(array.copy()))
    print("Separated array:", separated_array(array.copy()))
