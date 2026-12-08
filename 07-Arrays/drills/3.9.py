def compare(arr1, arr2):
  print("array1:", arr1)
  print("array2:", arr2)
  if arr1 == arr2:
    print("arrays are the same")
  else:
    print("arrays are not the same")


compare(["water","book","sky"], ["water","book","sky"])
compare([True,False],   [True,False,True])
compare([5,3,1],   [5,3,1])
compare([3,2,1],   [3,2])