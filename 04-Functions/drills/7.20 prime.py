def f(n):
    current = 1
    count = 0

    while count < n:
        current += 1
        prime = True

        for i in range(2, current):
            if current % i == 0:
                prime = False
                break

        if prime:
            count += 1

    return current