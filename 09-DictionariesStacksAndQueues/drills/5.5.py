paragraph = "cat dog mouse cat rat cat mouse"

words = paragraph.split()

repetition = {}

for i in words:
  if not i in repetition.keys():
    repetition[i] = 1
  else:
    repetition[i] += 1

print(repetition)