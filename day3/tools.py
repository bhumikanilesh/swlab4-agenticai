import re
from datetime import datetime


def calculator_tool(expression):
    cleaned_expression = re.sub(r"[^0-9+\-*/(). ]", "", expression)

    try:
        result = eval(cleaned_expression, {"__builtins__": {}}, {})
        return f"Calculator Result: {result}"
    except Exception:
        return "Calculator could not evaluate the expression."


def weather_tool(city):
    mocked_weather = {
        "delhi": "28 C, sunny",
        "mumbai": "31 C, humid",
        "kolkata": "30 C, cloudy",
        "chennai": "33 C, hot",
    }

    weather = mocked_weather.get(city.lower().strip(), "Weather data not available for this city.")
    return f"Weather in {city.title()}: {weather}"


def summarizer_tool(text):
    sentences = [sentence.strip() for sentence in text.split(".") if sentence.strip()]

    if not sentences:
        return "Summary: No meaningful text found."

    return f"Summary: {' . '.join(sentences[:2])}."


def date_tool():
    return f"Today's date is {datetime.now().strftime('%Y-%m-%d')}."
