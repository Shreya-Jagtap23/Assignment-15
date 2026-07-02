# write a lambda function using reduce() which accepts a list of numbers and return the maximum elements.

from functools import reduce

minimum = lambda NO1 , NO2 : NO1 if NO1 < NO2 else NO2

def main():

    data = [12,101,130,121,13]

    print("list of given numbers is : ", data)

    Rdata = reduce(minimum,data)

    print("minimum element is : ", Rdata)

if __name__ == "__main__":
    main()