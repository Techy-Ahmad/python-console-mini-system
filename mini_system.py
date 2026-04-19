def enter_info(user, pw):
    username = "Admin"
    password = "12345"
    if user == username and pw == password:
        return True
    else:
        return False


def login_system():
    attempts = 0

    for i in range(1, 4):
        print("Attempt", i, "/ 3")

        user_input = input("Enter your Username: ")
        pass_input = input("Enter your Password: ")

        result = enter_info(user_input, pass_input)

        if result:
            print("Login Success")
            break
        else:
            print("Login Denied")

        attempts += 1

    if attempts == 3:
        print("Account Locked")
    
def even_odd():
    try:
        num = int(input("Enter a number: "))

        if num % 2 == 0:
            print("Even Number")
        else:
            print("Odd Number")

    except:
        print("Invalid input! Please enter a number.")
        
def calculator():
    try:
        num1 = float(input("Enter first number: "))
        op = input("Enter operator (+, -, *, /): ")
        num2 = float(input("Enter second number: "))

        if op == "+":
            print("Result:", num1 + num2)

        elif op == "-":
            print("Result:", num1 - num2)

        elif op == "*":
            print("Result:", num1 * num2)

        elif op == "/":
            if num2 != 0:
                print("Result:", num1 / num2)
            else:
                print("Cannot divide by zero")

        else:
            print("Invalid operator")

    except:
        print("Invalid input! Please enter numbers only.")


def menu():
    print("1. Login System")
    print("2. Even/Odd")
    print("3. Calculator")
    print("4. Exit")


def main():
    while True:
        menu()
        choice = input("Choose an Option 1-4: ")

        if choice == "1":
            login_system()

        elif choice == "2":
            even_odd()

        elif choice == "3":
            calculator()

        elif choice == "4":
            print("Thank you for Visiting")
            break

        else:
            print("Invalid Choice!")


main()
