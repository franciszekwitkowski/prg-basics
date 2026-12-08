def f(n):
    a = 0
    b = 1
    for _ in range(n-1):
        a, b = b, a + b
    return a

if __name__ == "__main__":
    print(f(1))
    print(f(2))
    print(f(3))
    print(f(4))
    print(f(5))