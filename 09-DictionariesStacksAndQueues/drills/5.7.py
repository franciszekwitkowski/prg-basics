from statistics import mean

hotels_in_Krakow = [
   {"name":"Sky","price":320.00},
   {"name":"Metropol","price":480.00},
   {"name":"New Port","price":420.00},
   {"name":"Aparthotel","price":390.00}
]

hotels_in_Sopot = [
   {"name":"Focus","price":510.00},
   {"name":"Aqua","price":345.00},
   {"name":"La Boutique","price":390.00},
   {"name":"Marina","price":410.00}
]








def hotel_list(hotels):
  list = []
  for hotel in hotels:
    list.append(hotel["name"])
  return list

def avg_price(hotels):
  list = []
  for hotel in hotels:
    list.append(int(hotel["price"]))
  return list

print("Hotels in kraków:", end=" ")
print(",".join(hotel_list(hotels_in_Krakow)))
print("Average hotel price in Krakow:", end=" ")
print(int(mean(avg_price(hotels_in_Krakow))))

print("Hotels in Sopot:", end=" ")
print(",".join(hotel_list(hotels_in_Sopot)))
print("Average hotel price in Sopot:", end=" ")
print(int(mean(avg_price(hotels_in_Sopot))))

print("Cheaper hotels in:", end=" ")
if mean(avg_price(hotels_in_Sopot))  < mean(avg_price(hotels_in_Krakow)):
  print("Sopot")
else:
  print("Krakow")