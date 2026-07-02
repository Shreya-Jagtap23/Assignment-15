# write a lambda function using filter() which accepts a list of numbers and return the list of numbers divisiable by both 3 and 5 

divisiable = lambda NO : NO % 5 == 0 and NO % 3 == 0

def main():

    Num = [10, 20,15, 30, 45, 50, 60, 75, 80, 90 ]

    print("the given data list : ", Num)

    Fdata = list(filter(divisiable, Num))

    print("the divisiable numbers list is : ", Fdata)

if __name__ == "__main__":
    main()    