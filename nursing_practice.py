def show_welcome_message():
    print("Welcome to our Nursing practice program!")


def show_menu():
    print("\nMenu:")
    print("1. Hand Hygiene")
    print("2. Blood Pressure Check")


def show_hand_hygiene_steps():
    print("\nHand Hygiene Steps")
    print("1. Wet hands with clean water.")
    print("2. Put soap on hands.")
    print("3. Rub hands together for 20 seconds.")
    print("4. Wash off soap with water.")
    print("5. Dry hands with a clean towel.")


def get_blood_pressure():
    try:
        systolic = int(input("Enter the top number (Systolic): "))
        diastolic = int(input("Enter the bottom number (Diastolic): "))
        return systolic, diastolic
    except ValueError:
        print("Please enter valid whole numbers for blood pressure.")
        return None


def classify_blood_pressure(systolic, diastolic):
    if systolic < 90 or diastolic < 60:
        return "Low Blood Pressure"
    if systolic < 120 and diastolic < 80:
        return "Normal Blood Pressure"
    return "High Blood Pressure"


def check_blood_pressure():
    print("\nBlood Pressure Check")
    readings = get_blood_pressure()

    if readings is None:
        return

    systolic, diastolic = readings
    print(classify_blood_pressure(systolic, diastolic))


def main():
    show_welcome_message()
    show_menu()

    choice = input("Enter your choice (1 or 2): ").strip()

    if choice == "1":
        show_hand_hygiene_steps()
    elif choice == "2":
        check_blood_pressure()
    else:
        print("Invalid Choice")


if __name__ == "__main__":
    main()
