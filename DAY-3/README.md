# Day 3 – Building AI Agents with LangChain

**Workshop:** DriveReady OPC 2026 – AI Agents  
**Day:** 3  
**Project:** Sweet Crumbs Home Bakery AI Assistant

## 1. Objective

The objective of Day 3 is to build an AI-powered business assistant using LangChain and the Groq API. This task covers prompt templates, conversation history, automated testing, AI agents, temperature experiments, and creating a custom assistant for another business.

## 2. Technologies Used

- Python
- Google Colab
- LangChain
- LangChain-Groq
- Groq API
- CSV for test cases

## 3. Concepts Covered

### LangChain Integration
Used LangChain to connect a language model with Python and create reusable AI workflows.

### Prompt Templates
Used `ChatPromptTemplate` to define system instructions and customer questions.

### Conversation Memory
Used `MessagesPlaceholder` and a Python list to maintain conversation history and help the assistant remember earlier messages.

### Output Parsing
Used `StrOutputParser` to return the model's response as a string.

### Automated Testing
Created a CSV file containing customer questions and expected keywords to check whether the assistant's answers include the required information.

### AI Agents
Created an agent using LangChain's `create_agent` function to process customer questions.

### Temperature Experiment
Compared responses and test results using temperature values of `0.3` and `1.0`.

### Custom Business Assistant
Created a stationery shop assistant using business facts and pricing information.

## 4. Sweet Crumbs Home Bakery AI Assistant

The assistant uses the following business information:

| Product or rule | Details |
|---|---|
| Plum cake | ₹500 |
| Chocolate cake | ₹650 |
| Cupcake | ₹80 each |
| Order notice | 24 hours required |
| Eggless options | Available for all cakes |

### Assistant Rules

- Keep responses under 50 words.
- Be friendly and helpful.
- Reply in English or Telugu according to the customer's language.
- Never promise a delivery time or place.
- If information is unavailable, respond: "I'll check with the owner."
- Calculate totals carefully.

## 5. Automated Testing

Created `tests.csv` with five test cases covering:

1. Plum cake price.
2. Availability of eggless cakes.
3. Same-day ordering requirements.
4. Unknown delivery information.
5. Total price of six cupcakes.

The Python test function checks whether the expected keyword appears in the model's answer and reports the number of tests passed.

**Note:** These are basic keyword-based checks, not complete correctness evaluations. Actual results may vary between model responses.

## 6. Temperature Experiment

Tested the assistant using two temperature settings:

- `0.3` – Lower randomness and generally more focused responses.
- `1.0` – Higher randomness and potentially more varied responses.

Repeated the automated tests to observe how response variation can affect keyword-based test results.

## 7. Custom Stationery Shop Assistant

Created a second assistant for a stationery shop using these facts:

| Item | Price |
|---|---:|
| Notebook | ₹50 |
| Pen | ₹10 |
| Pencil | ₹5 |

The assistant answers pricing questions using the supplied facts and directs customers to the owner when information is unavailable.

## 8. How to Run

1. Open the notebook in Google Colab.
2. Add your Groq API key to Colab Secrets using the name `GROQ_API_KEY`.
3. Run the setup cell to install the required packages.
4. Execute the remaining cells in order.
5. Review the assistant responses and automated test results.

Install the dependencies locally with:

```bash
pip install langchain langchain-groq
```

For local execution, configure `GROQ_API_KEY` as an environment variable before running the Python script.

## 9. Learning Outcomes

After completing this task, I learned how to:

- Integrate LangChain with a language model.
- Create reusable prompt templates.
- Maintain conversational history.
- Parse model outputs into strings.
- Test AI responses using CSV-based test cases.
- Create a basic LangChain agent.
- Compare AI behaviour at different temperature settings.
- Build assistants for different businesses.

## 10. Conclusion

Day 3 provided hands-on experience in developing AI-powered business assistants using LangChain and Groq. The project combined prompt engineering, conversation history, automated testing, agent creation, and custom business instructions into practical Python workflows.

**Status:** Day 3 – Implementation notebook prepared.
