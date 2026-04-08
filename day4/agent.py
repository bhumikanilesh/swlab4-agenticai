from config import HF_API_KEY
from planner import create_plan
from tools import extract_numbers, average_tool, summarizer_tool


def execute_plan(plan, user_input):
    context = {}

    for step in plan:
        print(f"Executing step: {step}")

        if step == "extract_numbers":
            context["numbers"] = extract_numbers(user_input)
            print(f"Intermediate Output -> Numbers: {context['numbers']}")

        elif step == "compute_average":
            context["average"] = average_tool(context.get("numbers", []))
            print(f"Intermediate Output -> Average: {context['average']}")

        elif step == "summarize_result":
            average_value = context.get("average")
            if average_value is None:
                context["summary"] = "No average could be computed, so summary is unavailable."
            else:
                context["summary"] = summarizer_tool(average_value)
            print(f"Intermediate Output -> Summary: {context['summary']}")

    return context


def main():
    print("Multi-Step Planning Agent")
    print("Type 'exit' to quit.")
    print("Hugging Face key placeholder is stored in config.py if you want to extend this with an API-backed summarizer.")
    print(f"Current key status: {'Not added' if HF_API_KEY == 'PASTE_YOUR_HUGGING_FACE_API_KEY_HERE' else 'Added'}")

    while True:
        user_input = input("Enter your task: ").strip()

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        plan = create_plan(user_input)

        if not plan:
            print("Could not build a multi-step plan for this input.")
            continue

        print(f"Plan: {plan}")
        final_context = execute_plan(plan, user_input)

        if "summary" in final_context:
            print(f"\nFinal Response: {final_context['summary']}")
        elif "average" in final_context:
            print(f"\nFinal Response: Average = {final_context['average']}")


if __name__ == "__main__":
    main()
