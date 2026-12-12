import re

# read username and password from keyboard
username = "franekwitkowski"
password = "Sigma08_"

# pattern (criteria) for username and password
username_pattern = r'^[a-z]{6,}$'
password_pattern = r'^[A-Za-z0-9_]{8,}$'

# check if username and password are ok
username_match = re.match(username_pattern,username)
password_match = re.match(password_pattern,password)

# print results
if username_match and password_match:
   print("username and password are correct")
else:
   print("Invalid username or password")