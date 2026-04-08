# Assignment 3: LLM-Based Agent

## Objective

Use an LLM to decide which tool should handle the user request, with a fallback general chat mode for non-tool questions.

## Files

- `agent.py` -> LLM-based decision making and execution
- `tools.py` -> available tools
- `config.py` -> Hugging Face API settings

## Where To Insert The Hugging Face API Key

Open `config.py` and replace:

```python
HF_API_KEY = "PASTE_YOUR_HUGGING_FACE_API_KEY_HERE"
```

with your real key.

## How It Works

1. The user enters a request.
2. The agent sends a tool-selection prompt to Hugging Face.
3. The model decides the tool.
4. If a tool matches, the tool executes.
5. If no tool matches, the agent switches to general chat mode and asks the Hugging Face model to answer normally.
6. The agent prints logs containing input, tool, and output.

If the API key is missing or the API is unavailable, the program automatically uses a simulated decision system for tool selection so the assignment still runs. General chat mode needs a valid Hugging Face API key.

## Run

```bash
python agent.py
```

## Example Inputs

```text
calculate 100 / 5
weather Mumbai
summarize Agentic AI systems can reason, plan, and use tools to complete tasks.
date
what is agentic ai
```

## Learning Outcome

- Understand LLM integration
- Learn prompt-based decision making
- Practice AI-based tool selection
