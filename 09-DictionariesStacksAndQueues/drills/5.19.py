import json

with open("reservations.json", encoding="utf-8") as file:
  rooms = json.load(file)

def number_of_rooms(rooms):
  count = 0 
  for room in rooms["reservations"]:
    count +=1
  return count

def paid_reservations(rooms):
  count = 0
  for room in rooms["reservations"]:
    if room["paid"] == True:
      count += 1
  return count

def unpaid_reservations(rooms):
  count = 0
  for room in rooms["reservations"]:
    if room["paid"] == False:
      count += 1
  return count
  
def unpaid_reservations_value(rooms):
  count = 0
  for room in rooms["reservations"]:
    if room["paid"] == False:
      count += room["price_per_night"] * room["nights"]
  return count

def paid_reservations_value(rooms):
  count = 0
  for room in rooms["reservations"]:
    if room["paid"] == True:
      count += room["price_per_night"] * room["nights"]
  return count

print(number_of_rooms(rooms))
print(paid_reservations(rooms))
print(unpaid_reservations(rooms))
print(paid_reservations_value(rooms))
print(unpaid_reservations_value(rooms))