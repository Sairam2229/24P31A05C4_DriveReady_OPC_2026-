Day 4 -- Building Tool-Using AI Agents
Overview
This project builds AI assistants for Sweet Crumbs Home Bakery and a
stationery shop using LangChain and the Groq-hosted language model
openai/gpt-oss-20b.

The bakery agent can answer questions about menu prices and opening
hours, extract structured order details, and save confirmed orders to
Google Sheets. The stationery assistant demonstrates the same ideas in a
second business scenario.
Objectives
- Connect a LangChain application to a Groq chat model.
- Use Google authentication and gspread to work with Google Sheets.
- Define valid order data with Pydantic models.
- Create tools that calculate prices, check opening hours or catalogue
  items, and log orders.
- Build agents that choose tools to answer customer requests.
- Keep chat history and handle errors.
- Try test questions and count model/tool calls.
Technologies
- Python
- Google Colab
- LangChain and langchain-groq
- Groq API
- Pydantic
- gspread and Google Sheets
Bakery menu used in the notebook
  Item               Price
  Plum cake           ₹500
Chocolate cake      ₹650
Cupcake              ₹80

The notebook also defines bakery opening hours: Monday--Saturday, 9
AM--8 PM; Sunday, 10 AM--6 PM. The assistant is instructed to require 24
hours' notice, offer eggless versions, avoid inventing prices or opening
hours, and not promise delivery times.
Main features
1. Model setup
Installs the required packages and configures ChatGroq with the
openai/gpt-oss-20b model.
2. Google Sheets integration
Authenticates the Google account and opens or creates: -
Sweet Crumbs Orders - Stationery Shop Orders

The sheets store order details and totals.
3. Structured order extraction
Uses Pydantic models and LangChain structured output to extract fields
from natural-language messages. Bakery orders include customer name,
item, quantity, pickup date, and eggless preference. Stationery orders
include customer name, item, and quantity.
4. Agent tools
The bakery agent has tools for: - Calculating menu prices - Checking
opening hours - Saving validated orders

The stationery assistant has tools for: - Calculating stationery
prices - Checking catalogue items - Saving orders
5. Conversation and error handling
The bakery chat function retains message history and returns a fallback
response if the agent call fails. The system prompts ask the agents to
request missing information and not claim that an order was saved unless
the saving tool confirms it.
6. Test cases and tool-call inspection
The notebook tries invalid or incomplete requests, appends test cases to
tests.csv, runs example interactions, and inspects model messages and
tool-call counts.
Stationery example
  Item         Price
  Notebook       ₹50
Pen            ₹10
Pencil          ₹5
Requirements
The notebook is designed to run in Google Colab. It uses
Colab-specific authentication and Secrets, so the cells are not a plain
standalone Python script without changes.

Packages installed by the notebook:
pip install langchain langchain-groq gspread pydantic
Setup and run
1. Open TASK_4.ipynb in Google Colab.
2. In Colab, open Secrets and add a secret named GROQ_API_KEY
   with your Groq API key. Enable notebook access for that secret.
3. Run the notebook cells in order.
4. Complete the Google account authentication prompt when requested so
   the notebook can access Google Sheets.
5. Review the generated spreadsheet links and the printed agent
   responses.
6. Check the tests.csv file created or updated by the notebook.
Security: Never put your real API key in source code or commit it to
GitHub. Keep it in Colab Secrets.
Files
- TASK_4.ipynb --- notebook implementation and examples.
- README.md --- project description and setup instructions.
- tests.csv --- created or appended by the notebook with example
  test questions. Include it in the repository only if you want to
  submit the generated test data.
Learning outcomes
By working through this notebook, you practise connecting an LLM to
tools, validating structured order data, interacting with Google Sheets,
designing agent instructions, and testing tool-using assistants across
two small business examples.
Notes
- The notebook contains example interactions; run it to verify the
  outputs in your own Colab session.
- Google Sheets access depends on the Google account used during
  authentication.
- The agent should only confirm a saved order when the saving tool
  reports success.
