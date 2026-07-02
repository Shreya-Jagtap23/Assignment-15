# write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements

from functools import reduce

def product(X, Y):
    return X * Y 

def main():

    data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10 ]

    print("given data list : ", data)

    Reduce = (reduce(product,data))

    print("product of all elements in the data : ", Reduce)

if __name__ == "__main__":
    main()