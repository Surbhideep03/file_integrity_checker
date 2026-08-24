import hashlib
import os


HASH_FILE = "hash.txt"


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while True:
            data = file.read(4096)

            if not data:
                break

            sha256.update(data)

    return sha256.hexdigest()


def create_baseline(file_path):
    file_hash = calculate_hash(file_path)

    with open(HASH_FILE, "w") as file:
        file.write(file_hash)

    print("\nBaseline created successfully!")
    print("SHA-256 Hash:", file_hash)


def check_integrity(file_path):

    if not os.path.exists(HASH_FILE):
        print("\nNo baseline found!")
        print("Please create a baseline first.")
        return

    current_hash = calculate_hash(file_path)

    with open(HASH_FILE, "r") as file:
        original_hash = file.read().strip()

    print("\nOriginal Hash:")
    print(original_hash)

    print("\nCurrent Hash:")
    print(current_hash)

    if original_hash == current_hash:
        print("\nFile is safe. No changes detected.")
    else:
        print("\nWARNING! File has been modified.")


def main():

    print("==============================")
    print("   FILE INTEGRITY CHECKER")
    print("==============================")

    file_path = input("\nEnter file path: ")

    if not os.path.exists(file_path):
        print("\nFile does not exist!")
        return

    while True:

        print("\n---------- MENU ----------")
        print("1. Create Baseline")
        print("2. Check File Integrity")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            create_baseline(file_path)

        elif choice == "2":
            check_integrity(file_path)

        elif choice == "3":
            print("\nExiting program...")
            break

        else:
            print("\nInvalid choice! Please try again.")


if __name__ == "__main__":
    main()