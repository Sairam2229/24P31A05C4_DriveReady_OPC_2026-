# Day 1 – How LLMs Work and Your First API Call

## Objective
To understand Large Language Models (LLMs), learn how AI APIs work, and build a basic AI assistant using Python and the Groq API.

## Concepts Covered
- Introduction to Large Language Models (LLMs)
- Tokens and tokenization
- Temperature and response generation
- Context windows
- Memory and conversation history
- AI hallucinations
- Making API calls using Python

## Technologies Used
- Python
- Google Colab
- Groq API
- OpenAI Python SDK

## Project: Sweet Crumbs Home Bakery AI Assistant

The project creates a simple AI assistant for Sweet Crumbs Home Bakery to answer customer questions about cake prices, eggless options, and order requirements.

### Business Information
- Plum Cake: ₹500
- Chocolate Cake: ₹650
- Cupcake: ₹80
- Eggless cake options are available.
- Orders require 24 hours' notice.

### Assistant Features
- Answers customer questions using the provided business information.
- Provides friendly and concise responses.
- Responds in English or Telugu according to the customer's language.
- Avoids promising unconfirmed delivery times.
- Directs customers to the owner when information is unavailable.

## Experiments
1. **Temperature Experiment:** Compare responses using different temperature settings.
2. **Hallucination Experiment:** Observe how AI may generate unsupported information.
3. **Memory Experiment:** Understand how conversation history affects responses.
4. **Token Experiment:** Compare token usage for English and Telugu prompts.
5. **Custom Assistant Experiment:** Build an assistant for another business using specific facts and rules.

## Setup and Execution

### 1. Install the required library

```bash
pip install openai
```

### 2. Configure the API key

Create a Groq API key at [Groq Console](https://console.groq.com/keys).

In Google Colab, save it as a secret named `GROQ_API_KEY` and enable notebook access.

### 3. Run the program

Open `task.py` in an environment with Python and the required API key configured, then execute:

```bash
python task.py
```

## Security
- Never hardcode your API key in the source code.
- Never upload API keys or other secrets to GitHub.
- Store API credentials securely using environment variables or platform secrets.

## Learning Outcomes
- Understood the fundamentals of LLMs.
- Learned to connect Python with an AI model through an API.
- Explored temperature, tokens, memory, and context windows.
- Learned about hallucinations and the importance of reliable information.
- Practiced building a basic AI-powered business assistant.

## Repository Structure

```text
Roll_Number_DriveReady_OPC_2026/
└── Day-1/
    ├── task.py
    └── README.md
```

## Conclusion
This task provided hands-on experience with LLM fundamentals and API integration. The Sweet Crumbs Home Bakery assistant demonstrates how an existing AI model can be used to build a simple customer support application.

**Status:** Day 1 – AI Agents Workshop
