import re

text = input("Enter text: ")

pattern = r'[aeiouAEIOU]'
vowels = re.findall(pattern, text)

print(f"Number of vowels: {len(vowels)}")