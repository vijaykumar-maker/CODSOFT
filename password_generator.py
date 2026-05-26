import random
import string

print("\n========== PASSWORD GENERATOR ==========\n")

all_characters = string.ascii_letters + string.digits + string.punctuation

while True:
    try:
        length = int(input("Enter the password length: "))

        if length < 1:
            print("Length must be greater than 0!\n")
            continue

        # Generate password using list comprehension
        password = ''.join(random.choice(all_characters) for _ in range(length))

        print(f"\nYour Generated Password: {password}")

    except ValueError:
        print("\nInvalid input! Please enter numbers only.")
        continue

    choice = input("\nDo you want to generate another password? (yes/no): ").strip().lower()

    if choice != "yes":
        print("\nExiting Password Generator... Thank You!")
        break
