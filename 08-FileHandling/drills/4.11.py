with open('powers.txt', 'w') as file:
    for i in range(100):
        number = i + 1
        file.write(f"{number},")
        file.write(f"{number*number},")
        file.write(f"{number*number*number}")
        file.write("\n")