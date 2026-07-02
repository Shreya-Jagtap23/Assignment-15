# write a lambda function using filter() which accepts a list of numbers and return a list of even numbers.

checkeven = lambda No: No % 2 == 0
    
def main():
    data = [2, 3, 4, 5, 6, 7, 8]

    print("list of numbers is : " , data)

    Fdata = list(filter(checkeven,data))

    print("data after filtering even numbers : ", Fdata)

if __name__ == "__main__":
    main()
