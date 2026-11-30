# Day 2 – Prompts, Memory and the Python Agents Need

**Workshop:** AI Agents Workshop – Level 1 Fundamentals  
**Day:** 2  
**Platform:** Google Colab  
**Case Study:** Sweet Crumbs Home Bakery

## 1. Objective

Understand prompt design, conversation memory, structured JSON responses, Python functions, decorators, and error handling while building a basic bakery assistant using the Groq API.

## 2. Concepts Covered

- **Messages and roles:** `system`, `user`, and `assistant`
- **System prompts:** Defining the assistant's role, facts, rules, and response format
- **Few-shot prompting:** Providing examples to guide model responses
- **JSON:** Extracting structured order information
- **Conversation memory:** Resending chat history to maintain context
- **Python dictionaries:** Storing menu items and prices
- **Functions and type hints:** Creating reusable, documented functions
- **Decorators:** Adding logging behavior to functions
- **Error handling:** Using `try/except` for API and application errors

## 3. Technologies Used

- Python
- Google Colab
- Groq API
- OpenAI Python SDK

## 4. API Setup

1. Create a Groq API key at https://console.groq.com/keys.
2. In Google Colab, open **Secrets** and add `GROQ_API_KEY`.
3. Enable notebook access for the secret.
4. Install the SDK:

   ```bash
   pip install openai
   ```

5. Configure the Groq client using the OpenAI-compatible API endpoint.

Never hard-code your API key or commit it to GitHub.

## 5. Sweet Crumbs Home Bakery

The assistant uses the following sample menu:

| Item | Price |
|---|---:|
| Plum cake | ₹500 |
| Chocolate cake | ₹650 |
| Cupcake | ₹80 |

Additional facts:
- Orders require 24 hours' notice.
- Eggless versions are available for all cakes.
- The assistant must not promise delivery times.
- If information is unavailable, it should say: “I'll check with the owner.”

## 6. Experiments and Implementation

### Experiment 1 – Messages and Roles
Used system instructions and user messages to generate an AI response.

### Experiment 2 – System Prompt
Defined the bakery assistant's role, facts, rules, and response format.

### Experiment 3 – Few-Shot Classification
Provided examples to classify customer messages as `order`, `question`, or `complaint`.

### Experiment 4 – JSON Order Extraction
Asked the model to extract order details such as customer name, item, quantity, date, and eggless preference, then parsed the response using Python's `json` module.

### Experiment 5 – Conversation Memory
Stored messages in a Python list and resent the conversation history with each API request.

### Experiment 6 – Dictionaries and JSON
Stored menu prices in a dictionary and converted data between Python dictionaries and JSON.

### Experiment 7 – Functions and Type Hints
Created a reusable `get_price()` function with type hints and a docstring.

### Experiment 8 – Decorators
Created a logging decorator to print function calls and results.

### Experiment 9 – Error Handling
Used `try/except` to handle API errors such as rate limits and connection failures.

### Final Project – Bakery Chatbot
Combined prompt instructions, conversation history, menu data, helper functions, logging, and error handling in a basic interactive chatbot.

## 7. How to Run

1. Open the Day 2 notebook in Google Colab.
2. Add the `GROQ_API_KEY` secret and enable notebook access.
3. Install the dependency with `pip install openai`.
4. Run the cells from top to bottom.
5. Test the chatbot using customer messages such as:
   - “My name is Ravi.”
   - “I want two chocolate cakes.”
   - “What is my name?”
   - “What is the price of six cupcakes?”
   - “Do you deliver to Kakinada?”

**Note:** The chatbot's `get_price()` function is a separate helper and is not automatically invoked by the language model. API model availability can change; use a currently available Groq model if the configured model is unavailable.

## 8. Learning Outcomes

After completing Day 2, I learned how to:
- Design structured prompts and provide examples.
- Request and parse JSON output.
- Maintain conversational context by sending chat history.
- Use dictionaries, functions, type hints, and decorators in Python.
- Handle common API errors gracefully.
- Combine these concepts into a simple AI-powered customer support assistant.

## 9. Repository Structure

```text
Roll_Number_DriveReady_OPC_2026/
└── Day-2/
    ├── task.py
    └── README.md
```

## 10. Conclusion

Day 2 provided hands-on practice with prompt engineering, structured data, conversation history, Python programming techniques, and API error handling. These concepts were applied to a simple Sweet Crumbs Home Bakery assistant.

**Status:** Day 2 – Completed after running and testing the code.
