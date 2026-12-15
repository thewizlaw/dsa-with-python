def stairs(n):
    if n == 0 or n == 1:
        return 1

    a = 1
    b = 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def main():
    print(stairs(4))


if __name__ == "__main__":
    main()
