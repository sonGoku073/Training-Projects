from compute import add, subtract, multiply, divide

def get_numbers():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Enter valid numbers only.")
        return float("inf"), float("inf")
    else :
        return num1, num2
def menu():

    num1, num2 = get_numbers()
    if (num1 == float("inf") or num2 == float("inf")):
        return
    print("\n1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    
    try:
        user_choice = int(input("Choose an operation: "))
    except ValueError:
        print("\nInvalid Choice")
        return
    
    if user_choice not in range(1, 5):
        print("Invalid Choice")
        return
    
    if user_choice == 1:
        print(f"Result is: {add(num1, num2)}")
        return
    
    elif user_choice == 2:
        print(f"Result is: {subtract(num1, num2)}")
        return
    
    elif user_choice == 3:
        print(f"Result is: {multiply(num1, num2)}")
        return
    
    elif user_choice == 4:
        result = divide(num1, num2)
    
        if result != float("inf"):
            print(f"Result is: {result}")
            