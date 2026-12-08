def f(binary_number):
  for i in binary_number:
    if i != "0" and i != "1":
      return False
     
  return True

if __name__ in "__main__":
  binary_number = "0101010111" 
  if f(binary_number):
    print("True")
  else:
    print("False")