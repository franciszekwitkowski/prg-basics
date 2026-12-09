
arr1 = [1]
arr2 = [2]

def check_subset(arr1, arr2):
  for i in arr1:
    if not i in arr2:
      return False
  return True

print(check_subset(arr1, arr2))