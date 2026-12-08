computer_games = [
   "Minecraft", "Fortnite", "Cyberpunk 2077", "The Witcher 3",
   "League of Legends", "Valorant", "Grand Theft Auto V", 
   "Elden Ring", "Apex Legends", "Call of Duty: Warzone"
]

count = 0
computer_games = sorted(computer_games)

while count != 10:
  print(f"{count + 1}.", computer_games[count])
  count += 1

