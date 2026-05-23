print("\n=== CODSOFT CALCULATOR ===\n") 

while True:

    try:
        first_number = float(input("Enter First Number : "))
        second_number = float(input("Enter Second Number : "))

        print("\nChoose Operation")
        print("1 --> Addition")
        print("2 --> Subtraction")
        print("3 --> Multiplication")
        print("4 --> Division")

        option = input("\nEnter Choice : ")

        if option == "1":
            answer = first_number + second_number
            print(f"\nResult = {answer}")

        elif option == "2":
            answer = first_number - second_number
            print(f"\nResult = {answer}")

        elif option == "3":
            answer = first_number * second_number
            print(f"\nResult = {answer}")

        elif option == "4":

            if second_number == 0:
                print("\nDivision by zero is not allowed!")

            else:
                answer = first_number / second_number
                print(f"\nResult = {answer}")

        else:
            print("\nInvalid Option!")

    except ValueError:
        print("\nPlease enter valid numbers!")

    again = input("\nDo you want to calculate again? (yes/no): ").lower()

    if again != "yes":
        print("\nThank You For Using Calculator")
        break