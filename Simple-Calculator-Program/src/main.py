from menu import menu
def main():
    while True:
        choice = input("Do you want to use calculator? Type 'Y' or 'N': ").strip()

        if choice.upper() == 'N':
            print("Have a good day!")
            break
        elif choice.upper() != 'Y':
            print("Invalid Choice!")
            break
        else:
            menu()
            
        

if __name__ == "__main__":
    main()