# Assignment 2: Tool-Using Agent

## Objective

Extend the rule-based agent so it can use external tools.

## Files

- `agent.py` -> decides which tool to use
- `tools.py` -> contains the tool implementations

## Tools Implemented

- Calculator tool
- Weather tool using mocked data
- Text summarizer tool
- Date tool

## Run

```bash
python agent.py
```

## Example Inputs

```text
calculate 12 / 4
weather Delhi
summarize Artificial intelligence helps automate repetitive tasks. It can also improve productivity.
date
```

## Learning Outcome

- Understand tool abstraction
- Learn function calling through an agent
- Practice modular programming
