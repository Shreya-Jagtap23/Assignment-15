# write a lambda function using filter() which accepts a list of string and return the list of string having length greater than 5 

greater = lambda name : len(name) >= 5 

def main():
    names = ["Shreya", "Amit", "Rahul", "Priya"]

    print("this is the given list of string : ", names)

    Fdata = list(filter(greater, names))

    print("list of string having greater length : ", Fdata)

if __name__ == "__main__":
    main()