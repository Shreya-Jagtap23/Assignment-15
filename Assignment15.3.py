# write a lambda function using filter() which accepts a list of numbers and return a list of odd numbers.

checkodd = lambda No : No % 2 != 0

def main():

    data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    print("list of the given data is : ", data )

    Fdata = list(filter(checkodd,data))

    print("the list after filtering the odd numbers : ", Fdata)

if __name__ == "__main__":
    main()

