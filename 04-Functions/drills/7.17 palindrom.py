def f(palindrom):
  return palindrom == palindrom[::-1]

if __name__ == "__main__":
  print(f("aga"))
  print(f("tomek"))