import re


def extract_numbers(text):
    matches = re.findall(r"-?\d+(?:\.\d+)?", text)
    return [float(number) for number in matches]


def average_tool(numbers):
    if not numbers:
        return None
    return sum(numbers) / len(numbers)


def summarizer_tool(result):
    return f"The computed average is {result:.2f}. This means the input values have a central value of {result:.2f}."
