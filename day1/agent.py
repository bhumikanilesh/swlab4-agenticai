from datetime import datetime
import re


def handle_input():
    return input("Enter your command: ").strip()


def identify_intent(user_input):
    text = user_input.lower()

    if "hello" in text or "hi" in text:
        return "greeting"
    if "date" in text:
        return "date"
    if "calculate" in text:
        return "calculate"

    return "unknown"


def calculate_expression(user_input):
    expression = user_input.lower().replace("calculate", "").strip()
    expression = re.sub(r"[^0-9+\-*/(). ]", "", expression)

    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return f"Result: {result}"
    except Exception:
        return "Sorry, I could not calculate that expression."


def execute_action(intent, user_input):
    if intent == "greeting":
        return "Hello! I am your rule-based AI agent."
    if intent == "date":
        return f"Today's date is {datetime.now().strftime('%Y-%m-%d')}."
    if intent == "calculate":
        return calculate_expression(user_input)

    return "Sorry, I do not understand that command."


def main():
    print("Rule-Based AI Agent")
    print("Type 'exit' to quit.")

    while True:
        user_input = handle_input()

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        intent = identify_intent(user_input)
        response = execute_action(intent, user_input)
        print(response)


if __name__ == "__main__":
    main()
