# write a lambda function using reduce() which accepts a list of numbers and return the maximum elements

from functools import reduce

maximum = lambda No1, No2: No1 if No1 > No2 else No2

def main():
    data = [10, 25, 8, 45, 12]

    print("Input data is:", data)

    result = reduce(maximum, data)

    print("Maximum element is:", result)

if __name__ == "__main__":
    main()