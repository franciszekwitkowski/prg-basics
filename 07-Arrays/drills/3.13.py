array = [15, 38, 7, 23, 14]
number = int(input("number: "))

def occur(number, array):
  if number in array:
    return True
  else: 
    return False


print(f"Number: {number}")
print(f"Array: {array}")
if occur(number, array):
  print(f"Result: number {number} apears in the array")
else: 
  print(f"Result: number {number} does not apear in the array")