"""Interactive quiz for evaluating basic nursing skills knowledge."""


SKILLS = {
    "1": {
        "name": "Hand Hygiene",
        "feedback": "Review the complete sequence: wet, apply soap, rub for 20 seconds, rinse, and dry.",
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
                "options": ["Rinse immediately", "Apply soap", "Dry your hands", "Touch the faucet"],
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
        "feedback": "Review patient positioning, cuff placement, a quiet measurement environment, and reporting procedures.",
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
    """Display the skill choices and exit option."""
    print("\nNursing Skills Evaluation")
    print("-------------------------")
    for choice, skill in SKILLS.items():
        print(f"{choice}. {skill['name']}")
    print("Q. Quit")


def get_menu_choice():
    """Prompt until the user enters a valid menu choice."""
    valid_choices = set(SKILLS) | {"Q"}

    while True:
        choice = input("Enter your choice (1, 2, or Q): ").strip().upper()
        if choice in valid_choices:
            return choice
        print("Invalid choice. Please enter 1, 2, or Q.")


def get_answer(option_count):
    """Prompt until the user enters a valid multiple-choice letter."""
    valid_answers = {chr(ord("A") + index) for index in range(option_count)}

    while True:
        answer = input("Your answer: ").strip().upper()
        if answer in valid_answers:
            return ord(answer) - ord("A")
        choices = ", ".join(sorted(valid_answers))
        print(f"Invalid answer. Please enter one of: {choices}.")


def ask_question(question, question_number, question_total):
    """Ask one question and return True if it is answered correctly."""
    print(f"\nQuestion {question_number} of {question_total}: {question['prompt']}")

    for index, option in enumerate(question["options"]):
        letter = chr(ord("A") + index)
        print(f"  {letter}. {option}")

    selected_index = get_answer(len(question["options"]))

    if selected_index == question["answer"]:
        print("Correct!")
        return True

    correct_letter = chr(ord("A") + question["answer"])
    correct_answer = question["options"][question["answer"]]
    print(f"Incorrect. The correct answer is {correct_letter}: {correct_answer}")
    return False


def get_performance_feedback(score, total, skill_name, missed_topics):
    """Return feedback based on the user's score and missed questions."""
    percentage = round((score / total) * 100)

    if percentage == 100:
        level = "Excellent work!"
        guidance = f"You demonstrated excellent knowledge of {skill_name}."
    elif percentage >= 80:
        level = "Very good!"
        guidance = "Review the missed topic and you will be ready to practice confidently."
    elif percentage >= 60:
        level = "Good effort."
        guidance = "Practice the missed step and review the skill sequence again."
    else:
        level = "Keep practicing."
        guidance = "Review the entire skill sequence before trying the evaluation again."

    print(f"\nScore: {score}/{total} ({percentage}%)")
    print(level)
    print(guidance)

    if missed_topics:
        print("Areas to review:")
        for topic in missed_topics:
            print(f"- {topic}")


def evaluate_skill(skill):
    """Evaluate a selected nursing skill and print detailed feedback."""
    print(f"\n--- {skill['name']} Skills Evaluation ---")

    score = 0
    missed_topics = []
    questions = skill["questions"]

    for number, question in enumerate(questions, start=1):
        if ask_question(question, number, len(questions)):
            score += 1
        else:
            missed_topics.append(question["prompt"])

    get_performance_feedback(score, len(questions), skill["name"], missed_topics)

    if missed_topics:
        print("Skill reminder:")
        print(skill["feedback"])

    print("This quiz supports learning and does not replace clinical training or local protocols.")


def main():
    """Run the Nursing Skills Evaluation system."""
    print("Welcome to the Nursing Skills Evaluation system!")

    while True:
        display_menu()
        choice = get_menu_choice()

        if choice == "Q":
            print("Thank you for practicing. Goodbye!")
            break

        evaluate_skill(SKILLS[choice])


if __name__ == "__main__":
    main()
