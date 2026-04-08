# Assignment 1: Rule-Based AI Agent

## Objective

Build a simple AI agent using rule-based logic.

## Features

- Takes user input
- Identifies intent using keyword matching
- Performs an action
- Demonstrates input -> decision -> action flow

## How It Works

1. `handle_input()` accepts the user command.
2. `identify_intent()` checks keywords like `hello`, `date`, and `calculate`.
3. `execute_action()` runs the correct action.

## Run

```bash
python agent.py
```

## Example Inputs

```text
hello
date
calculate 2 + 3
```

## Learning Outcome

- Understand basic agent architecture
- Learn rule-based reasoning
- Practice modular Python design
