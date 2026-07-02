# write a lambda function using reduce() which accepts a list of numbers and return the adition of all elements.
from functools import reduce

addition = lambda NO1 , NO2  : NO1 + NO2 

def main():
    data = [1, 2, 3, 4, 5, 6, 7, 8]

    print("list of the given data is : ", data)

    Rdata = reduce(addition,data)
    
    print("Addition of all elements is:", Rdata)

if __name__ == "__main__":
    main()