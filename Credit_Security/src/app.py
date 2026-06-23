
import json
from card_security import (
    encrypt_credit,
    decrypt_credit,
    mask_credit,
    generate_token
)

DATABASE = "storage.json"

def save_card():
    credit = input("Enter Credit Number: ")

    if len(credit) != 16 or not credit.isdigit():
        print("Invalid Credit Number")
        return

    encrypted_credit = encrypt_credit(credit)
    masked_credit = mask_credit(credit)
    token = generate_token(credit)

    record = {
        "token": token,
        "masked_credit": masked_credit,
        "encrypted_credit": encrypted_credit
    }

    try:
        with open(DATABASE, "r") as file:
            data = json.load(file)
    except:
        data = []

    data.append(record)

    with open(DATABASE, "w") as file:
        json.dump(data, file, indent=4)

    print("\nCard Stored Successfully")
    print("Token:", token)
    print("Masked Credit:", masked_credit)


def retrieve_card():
    token = input("Enter Token: ")

    try:
        with open(DATABASE, "r") as file:
            data = json.load(file)

        for record in data:
            if record["token"] == token:
                credit = decrypt_credit(
                    record["encrypted_credit"]
                )

                print("\nOriginal Credit Number:", credit2)
                return

        print("Token not found")

    except:
        print("Database Empty")


def main():
    while True:
        print("\n===== CARD SECURITY SYSTEM =====")
        print("1. Store Card")
        print("2. Retrieve Card")
        print("3. Exit")

        choice = input("Select: ")

        if choice == "1":
            save_card()

        elif choice == "2":
            retrieve_card()

        elif choice == "3":
            break

        else:
            print("Invalid Choice")


if __name__ == "__main__":
    main()