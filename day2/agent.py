from tools import calculator_tool, weather_tool, summarizer_tool, date_tool


def decide_tool(user_input):
    text = user_input.lower()

    if text.startswith("calculate"):
        return "calculator"
    if text.startswith("weather"):
        return "weather"
    if text.startswith("summarize"):
        return "summarizer"
    if "date" in text:
        return "date"

    return "unknown"


def execute_tool(tool_name, user_input):
    if tool_name == "calculator":
        expression = user_input.replace("calculate", "", 1).strip()
        return calculator_tool(expression)

    if tool_name == "weather":
        city = user_input.replace("weather", "", 1).strip()
        return weather_tool(city)

    if tool_name == "summarizer":
        text = user_input.replace("summarize", "", 1).strip()
        return summarizer_tool(text)

    if tool_name == "date":
        return date_tool()

    return "No matching tool found for this request."


def main():
    print("Tool-Using AI Agent")
    print("Available commands: calculate, weather, summarize, date")
    print("Type 'exit' to quit.")

    while True:
        user_input = input("Enter your request: ").strip()

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        tool_name = decide_tool(user_input)
        output = execute_tool(tool_name, user_input)
        print(output)


if __name__ == "__main__":
    main()
