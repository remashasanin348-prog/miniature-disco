"""Interactive quiz for evaluating basic nursing skills knowledge."""

SKILLS = {
    "1": {
        "name": "Hand Hygiene",
        "questions": [
            {
                "prompt": "What should you do first?",
                "options": [
                    "Wet your hands with clean water",
                    "Dry your hands with a towel",
                    "Apply lotion",
                    "Put on gloves",
                ],
                "answer": 0,
            },
            {
                "prompt": "After wetting your hands, what comes next?",
                "options": [
                    "Rinse immediately",
                    "Apply soap",
                    "Dry your hands",
                    "Touch the faucet",
                ],
                "answer": 1,
            },
            {
                "prompt": "How long should you rub your hands together?",
                "options": ["5 seconds", "10 seconds", "20 seconds", "60 seconds"],
                "answer": 2,
            },
            {
                "prompt": "What should you do after rubbing your hands with soap?",
                "options": [
                    "Wipe them on your clothes",
                    "Rinse off the soap with water",
                    "Apply more soap and stop",
                    "Put on gloves without rinsing",
                ],
                "answer": 1,
            },
            {
                "prompt": "How should you finish the hand hygiene steps?",
                "options": [
                    "Dry your hands with a clean towel",
                    "Leave your hands wet",
                    "Wipe your hands on your clothes",
                    "Touch shared equipment",
                ],
                "answer": 0,
            },
        ],
    },
    "2": {
        "name": "Measuring Blood Pressure",
        "questions": [
            {
                "prompt": "What should the patient do before a blood pressure measurement?",
                "options": [
                    "Sit quietly and rest for a few minutes",
                    "Run up a flight of stairs",
                    "Talk continuously during the measurement",
                    "Stand with the arm hanging down",
                ],
                "answer": 0,
            },
            {
                "prompt": "How should the patient's arm be positioned?",
                "options": [
                    "Supported at about heart level",
                    "Raised above the head",
                    "Hanging unsupported",
                    "Bent tightly across the chest",
                ],
                "answer": 0,
            },
            {
                "prompt": "Where should the blood pressure cuff be placed?",
                "options": [
                    "Over thick clothing",
                    "On the upper arm, following the cuff instructions",
                    "Around the wrist regardless of the device",
                    "Loosely around the forearm",
                ],
                "answer": 1,
            },
            {
                "prompt": "What should you do while the measurement is being taken?",
                "options": [
                    "Ask the patient to talk",
                    "Keep the patient quiet and still",
                    "Move the cuff to another arm",
                    "Have the patient stand up",
                ],
                "answer": 1,
            },
            {
                "prompt": "After measuring, what is an important next step?",
                "options": [
                    "Record and report the reading according to the care setting's procedure",
                    "Guess the reading if it was not clear",
                    "Discard the reading",
                    "Diagnose the patient based on one reading",
                ],
                "answer": 0,
            },
        ],
    },
}


def display_menu():
    """Display available nursing skills and the exit option."""
    print("\nSelect a skill to evaluate:")
    for key, skill in SKILLS.items():
        print(f"{key}. {skill['name']}")
    print("Q. Quit")


def ask_question(question, number, total):
    """Ask one multiple-choice question and return whether it was correct."""
    print(f"\nQuestion {number} of {total}: {question['prompt']}")
    for index, option in enumerate(question["options"]):
        print(f"  {chr(65 + index)}. {option}")

    valid_answers = {chr(65 + index) for index in range(len(question["options"]))}
    while True:
        response = input("Your answer (A-D): ").strip().upper()
        if response in valid_answers:
            break
        print("Please enter one of the listed letters.")

    selected_index = ord(response) - ord("A")
    if selected_index == question["answer"]:
        print("Correct!")
        return True

    correct_option = question["options"][question["answer"]]
    print(f"Not quite. The correct answer is {chr(65 + question['answer'])}: {correct_option}.")
    return False


def evaluate_skill(skill):
    """Run the selected skill quiz and provide score-based feedback."""
    print(f"\n--- {skill['name']} Skills Evaluation ---")
    score = 0
    total = len(skill["questions"])

    for number, question in enumerate(skill["questions"], start=1):
        if ask_question(question, number, total):
            score += 1

    percentage = score / total * 100
    print(f"\nYour score: {score}/{total} ({percentage:.0f}%).")

    if percentage == 100:
        print("Excellent work! You answered every question correctly.")
    elif percentage >= 60:
        print("Good effort. Review any missed steps to strengthen your knowledge.")
    else:
        print("Keep practicing. Review the skill steps and try again.")

    print("This quiz is for learning and does not replace clinical training or local protocols.")


def main():
    """Run the Nursing Skills Evaluation system."""
    print("Welcome to the Nursing Skills Evaluation system!")

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip().upper()

        if choice == "Q":
            print("Thank you for practicing. Goodbye!")
            break
        elif choice in SKILLS:
            evaluate_skill(SKILLS[choice])
        else:
            print("Invalid choice. Please select 1, 2, or Q.")


if __name__ == "__main__":
    main()
