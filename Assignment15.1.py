# write a lambda function using Map () which accepts a list of numbers and return a list a square of each number.

square = lambda data : data * data

def main():
    data = [2, 3, 4 ,5 ,6 ]

    print("Input data is : ",data)

    MData = list(map(square, data))

    print("Data after map : ",MData)

if __name__ == "__main__":
    main()