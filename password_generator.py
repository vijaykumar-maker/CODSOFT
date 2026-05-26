import random
import string

print("\n===== PASSWORD GENERATOR =====\n")

while True:

    try:
        password_length = int(input("Enter Password Length: "))

        if password_length <= 0:
            print("Please enter a number greater than 0")
            continue

        characters = string.ascii_letters + string.digits + string.punctuation

        generated_password = ""

        for i in range(password_length):
            generated_password += random.choice(characters)

        print("\nGenerated Password:", generated_password)

    except ValueError:
        print("\nPlease enter a valid number!")

    again = input("\nGenerate another password? (yes/no): ").lower()

    if again != "yes":
        print("\nThank You For Using Password Generator")
        break