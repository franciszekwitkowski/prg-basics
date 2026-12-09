'''
Define a function rand_elem(array) that returns a randomly selected array element. Using the function, print a few randomly selected array elements.
'''
arr = [2,3,4,5,6]
import random


def rand_elem(array):
  number = random.randint(0, len(arr) - 1)
  return array[number]

for i in range(5):
  print(rand_elem(arr))