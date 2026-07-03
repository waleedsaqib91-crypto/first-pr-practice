import sys


def add(a, b):
    return a + b


if __name__ == "__main__":
    a, b = float(sys.argv[1]), float(sys.argv[2])
    print(add(a, b))
