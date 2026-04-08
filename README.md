# Software Lab 4: Agentic AI Systems

This repository contains four progressive assignments for learning Agentic AI systems.

## Repository Structure

```text
swlab4-agenticai
|
|-- day1
|-- day2
|-- day3
|-- day4
|-- requirements.txt
|-- .gitignore
```

## Software Requirements

- Python 3.9 or above
- pip
- GitHub account
- Optional Hugging Face API key for LLM-based assignments

## Installation

```bash
python -m venv venv
```

### On Windows

```bash
venv\Scripts\activate
pip install -r requirements.txt
```

### On Linux / WSL

```bash
source venv/bin/activate
pip install -r requirements.txt
```

## Where To Insert Your Hugging Face API Key

Paste your key in these files:

- `day3/config.py`
- `day4/config.py`

Replace this line:

```python
HF_API_KEY = "PASTE_YOUR_HUGGING_FACE_API_KEY_HERE"
```

with your real Hugging Face API key.

## Running Each Assignment

```bash
cd day1
python agent.py
```

```bash
cd day2
python agent.py
```

```bash
cd day3
python agent.py
```

```bash
cd day4
python agent.py
```

## GitHub Submission Steps

```bash
git init
git add .
git commit -m "Add Software Lab 4 Agentic AI assignments"
git branch -M main
git remote add origin <your-github-repo-url>
git push -u origin main
```
