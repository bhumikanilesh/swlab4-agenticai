import json
import requests

from config import HF_API_KEY, HF_MODEL
from tools import calculator_tool, weather_tool, summarizer_tool, date_tool


def query_huggingface(prompt):
    if HF_API_KEY == "PASTE_YOUR_HUGGING_FACE_API_KEY_HERE":
        return None

    api_url = f"https://api-inference.huggingface.co/models/{HF_MODEL}"
    headers = {"Authorization": f"Bearer {HF_API_KEY}"}
    payload = {"inputs": prompt}

    try:
        response = requests.post(api_url, headers=headers, json=payload, timeout=60)
        response.raise_for_status()
        data = response.json()

        if isinstance(data, list) and data and "generated_text" in data[0]:
            return data[0]["generated_text"]

        if isinstance(data, dict) and "generated_text" in data:
            return data["generated_text"]

        return str(data)
    except Exception as error:
        return f"ERROR: {error}"


def simulated_llm_decision(user_input):
    text = user_input.lower()

    if "calculate" in text or any(symbol in text for symbol in ["+", "-", "*", "/"]):
        return "calculator"
    if "weather" in text:
        return "weather"
    if "summarize" in text or "summary" in text:
        return "summarizer"
    if "date" in text:
        return "date"

    return "unknown"


def llm_choose_tool(user_input):
    prompt = f"""
You are a tool selection agent.
Choose exactly one tool from this list:
- calculator
- weather
- summarizer
- date
- unknown

User request: {user_input}

Return only the tool name.
""".strip()

    result = query_huggingface(prompt)

    if result is None or str(result).startswith("ERROR:"):
        return simulated_llm_decision(user_input)

    answer = result.lower()

    for tool_name in ["calculator", "weather", "summarizer", "date", "unknown"]:
        if tool_name in answer:
            return tool_name

    return simulated_llm_decision(user_input)


def general_chat(user_input):
    prompt = f"""
You are a helpful AI assistant.
Answer the user's question in a clear and concise way.

User request: {user_input}
""".strip()

    result = query_huggingface(prompt)

    if result is None:
        return "General chat mode needs a Hugging Face API key. Add your key in config.py to enable normal LLM answers."

    if str(result).startswith("ERROR:"):
        return f"General chat mode could not get a response from Hugging Face. {result}"

    return str(result).strip()


def execute_tool(tool_name, user_input):
    if tool_name == "calculator":
        expression = user_input.replace("calculate", "", 1).strip()
        return calculator_tool(expression)

    if tool_name == "weather":
        city = user_input.lower().replace("weather", "", 1).strip()
        return weather_tool(city)

    if tool_name == "summarizer":
        text = user_input.replace("summarize", "", 1).strip()
        return summarizer_tool(text)

    if tool_name == "date":
        return date_tool()

    return general_chat(user_input)


def log_interaction(user_input, selected_tool, output):
    log_entry = {
        "input": user_input,
        "selected_tool": selected_tool,
        "output": output,
    }
    print("\nLOG:")
    print(json.dumps(log_entry, indent=2))


def main():
    print("LLM-Based Agent")
    print("The agent uses tools when possible and falls back to general chat for other questions.")
    print("Type 'exit' to quit.")

    while True:
        user_input = input("Enter your request: ").strip()

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        selected_tool = llm_choose_tool(user_input)
        output = execute_tool(selected_tool, user_input)
        print(output)
        log_interaction(user_input, selected_tool, output)


if __name__ == "__main__":
    main()
