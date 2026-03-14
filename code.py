import os

def greeting():
    print("\n*** WELCOME TO FILE PROGRAM ***\n")
    print("Select an option:")
    print("1. Read a file")
    print("2. Write to a file")
    print("3. Create a new file")
    print("4. End program")


def read_file():
    name = input("Enter the file name: ")
    try:
        with open(name, "r") as f:
            print("\nFile Content:\n")
            print(f.read())
    except FileNotFoundError:
        print("Error: File not found.")


def write_file():
    name = input("Enter the file name: ")
    content = input("Write what you want to add: ")

    try:
        with open(name, "a") as f:
            f.write(content + "\n")
        print("Content successfully written.\n")
    except Exception as e:
        print("Error:", e)


def create_file():
    name = input("Enter the new file name: ")

    try:
        with open(name, "x"):
            pass
        print("File created successfully.\n")
    except FileExistsError:
        print("Error: File already exists.\n")


while True:

    greeting()

    choice = input("\nEnter your choice: ")

    if choice == "1":
        read_file()

    elif choice == "2":
        write_file()

    elif choice == "3":
        create_file()

    elif choice == "4":
        print("Program ended.")
        break

    else:
        print("Invalid choice. Please try again.")