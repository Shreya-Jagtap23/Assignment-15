# write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers

checkeven = lambda NO: NO % 2 == 0
    
def main():

    data = [2,3,4,5,6,7,8,9]

    print("given data list: ", data)

    Fdata = list(filter(checkeven,data))

    print("list after sorting even numbers : ", Fdata)

    print("counts of even numbers : ",(len(Fdata)))


if __name__ == "__main__":
    main()
       
