# MathAgent

MathAgent is an AI-powered mathematics tutor that combines a structured mathematical knowledge base with Large Language Models to provide explainable mathematical assistance.

---

## Features

- Explain mathematical concepts
- Generate mathematical proofs
- Solve mathematical problems step by step
- Knowledge retrieval
- Skill-based prompting
- Modular architecture

---

## Project Structure

```
MathAgent/
│
├── app/
├── knowledge/
├── skills/
├── main.py
├── requirements.txt
├── .env.example
└── README.md
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/MathAgent.git
cd MathAgent
```

---

### 2. Install Python packages

```bash
pip install -r requirements.txt
```

---

### 3. Create a .env file

Create a file named

```
.env
```

and add

```text
GROQ_API_KEY=your_api_key_here
MODEL=llama-3.3-70b-versatile
```

Get a free API key from:

https://console.groq.com/

---

### 4. Run

```bash
python main.py
```

---

## Example

```
You:
Explain Wilson's theorem

MathAgent:
Wilson's theorem states...
```

---

## Knowledge Base

Knowledge is stored in Markdown files inside

```
knowledge/
```

Each topic contains

- Summary
- Statement
- Proof
- Examples
- Applications
- Related concepts

---

## Skills

Prompt templates are stored inside

```
skills/
```

Different skills are automatically selected depending on the user's question.

---

## Technology

- Python
- Groq API
- Llama 3.3 70B
- Rich
- Markdown Knowledge Base

---

## License

MIT License
