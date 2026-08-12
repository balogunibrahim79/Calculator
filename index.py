def Multiplication():
    val1 = int(input("Enter value 1>>> "))
    val2 = int(input("Enter value 2>>> "))
    print(val1 * val2)
def Addition():
    val1 = int(input("Enter value 1>>> "))
    val2 = int(input("Enter value 2>>> "))
    print(val1 + val2)
def Subtraction():
    val1 = int(input("Enter value 1>>> "))
    val2 = int(input("Enter value 2>>> "))
    print(val1 - val2)
def Division():
    val1 = int(input("Enter value 1>>> "))
    val2 = int(input("Enter value 2>>> "))
    print(val1 / val2)

def calculator():
    while True:
        print("1. Multiplication\n2. Addition\n3. Subtraction\n4.Division\n5. Exit")

        user = input("Enter your choice>>>  ")
        if user == "1":
           Multiplication()
        elif user == "2":
            Addition()
        elif user == "3":
            Subtraction()
        elif user == "4":
            Division()
        elif user == "5":
            break
        else:
            print("Invalid Choice")  

calculator()