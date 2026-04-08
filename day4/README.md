# Assignment 4: Multi-Step Agent (Planning)

## Objective

Build an agent that can break a task into smaller steps and execute them one by one.

## Files

- `agent.py` -> main multi-step execution flow
- `planner.py` -> creates the execution plan
- `tools.py` -> step-level tools
- `config.py` -> Hugging Face key placeholder for future extension

## Where To Insert The Hugging Face API Key

Open `config.py` and replace:

```python
HF_API_KEY = "PASTE_YOUR_HUGGING_FACE_API_KEY_HERE"
```

with your real key if you want to extend the summarization step later.

## How It Works

1. The planner reads the user request.
2. It creates a sequence of steps.
3. The agent executes each step in order.
4. Intermediate outputs are printed.
5. A final answer is generated.

## Example Input

```text
Find the average of 5, 10, 15 and summarize the result
```

## Expected Flow

1. Extract numbers
2. Compute average
3. Summarize the result

## Run

```bash
python agent.py
```

## Learning Outcome

- Understand task decomposition
- Learn sequential reasoning
- Practice planning-based agents
