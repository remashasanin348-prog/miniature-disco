def main():
    print("Welcome to our Nursing practice program!")
    print("\nMenu:")
    print("1. Hand Hygiene")
    print("2. Blood Pressure Check")

    choice = input("Enter your choice (1 or 2): ").strip()

    if choice == "1":
        print("\nHand Hygiene Steps")
        print("1. Wet hands with clean water.")
        print("2. Put soap on hands.")
        print("3. Rub hands together for 20 seconds.")
        print("4. Wash off soap with water.")
        print("5. Dry hands with a clean towel.")
    elif choice == "2":
        print("\nBlood Pressure Check")
        try:
            systolic = int(input("Enter the top number (Systolic): "))
            diastolic = int(input("Enter the bottom number (Diastolic): "))
        except ValueError:
            print("Please enter valid whole numbers for blood pressure.")
            return

        if systolic < 90 or diastolic < 60:
            print("Low Blood Pressure")
        elif systolic < 120 and diastolic < 80:
            print("Normal Blood Pressure")
        else:
            print("High Blood Pressure")
    else:
        print("Invalid Choice")


if __name__ == "__main__":
    main()
