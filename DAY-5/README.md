AI-Powered Stationery Shop Assistant
An AI-powered customer-support assistant for a stationery shop, built in a Google Colab notebook using LangChain, LangGraph, Groq, ChromaDB, Pydantic, and Google Sheets.

The assistant answers questions about product prices, shop hours, returns, payments, delivery, bulk orders, and pickup. It can calculate prices, search shop policies, keep conversation memory by customer/thread ID, and save confirmed orders to Google Sheets after stock verification.
Features
- AI chat assistant: Uses the Groq-hosted openai/gpt-oss-20b model through LangChain.
- Product price calculation: Notebook — Rs 50, pen — Rs 10, pencil — Rs 5.
- Shop information: Open 9 AM–8 PM, Monday through Saturday; closed Sunday.
- Policy search (RAG): Stores 20 business facts in a ChromaDB collection and retrieves relevant facts for questions.
- Order validation: Uses Pydantic to validate the customer's name, product, and quantity.
- Google Sheets logging: Records confirmed orders with name, item, quantity, and total.
- Conversation memory: Uses LangGraph's InMemorySaver with a thread ID.
- CSV-based evaluation: Reads questions and expected answer keywords from tests.csv.
Project files
.
├── TASK_5.ipynb          # Main Google Colab notebook
├── business_facts.txt    # Shop facts and policies used by retrieval
├── tests.csv             # Test questions and expected answer keywords
└── README.md             # Project documentation
The notebook creates business_facts.txt and tests.csv when the corresponding %%writefile cells run in Google Colab.

Technology stack
- Python
- Google Colab
- LangChain and langchain-groq
- LangGraph
- Groq API
- ChromaDB
- Pydantic
- gspread and Google Sheets
- CSV
Setup and run
1. Open the notebook
Upload TASK_5.ipynb to Google Colab and open it.
2. Install dependencies
Run the notebook's installation cell:
!pip install -q langchain langchain-groq langgraph chromadb gspread pydantic
3. Configure the Groq API key
Create a Groq API key in your Groq account. In Google Colab, open Secrets (key icon) and add a secret named:
GROQ_API_KEY
Enable notebook access for that secret. Do not paste API keys into public notebooks or commit them to GitHub.

The notebook reads the secret with:
from google.colab import userdata
import os

os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")
4. Run the notebook cells in order
Run each cell from top to bottom. The notebook configures the model, creates the shop facts, stores them in ChromaDB, defines tools, connects Google Sheets, creates the agent, and runs sample conversations and tests.
5. Authorize Google Sheets
When prompted, authenticate your Google account. The notebook opens a spreadsheet named Stationery Shop Orders, or creates it if it does not exist. It records orders in columns:

name | item | quantity | total
6. Chat with the assistant
Run the final interactive cell, enter a customer/thread ID, and type questions. Enter exit to stop.

Example questions:
What is the price of a notebook?
How much for 5 notebooks?
Can I pay digitally?
Can I return a damaged product?
Do you deliver to my house?
Are you open on Sunday?
Business facts used
- Notebook: Rs 50
- Pen: Rs 10
- Pencil: Rs 5
- Opening hours: 9 AM to 8 PM, Monday to Saturday
- Closed on Sundays
- Payments: cash and UPI
- Damaged products can be returned within 7 days
- Used products cannot be returned
- Bulk discounts require owner approval
- Home delivery is unavailable; customers can collect orders from the shop
- Orders are recorded in Google Sheets
- Product availability must be checked before confirming an order
Prices may change. The assistant should refer unlisted products and unsupported policies to the shop owner.
Order safety rules
The notebook's order tool is designed to save an order only when both conditions are true:
1. The customer has confirmed the order.
2. The owner has verified stock availability.
The tool also validates the customer's name, listed product, and quantity. Do not treat catalogue listing as proof of live stock availability.
Tests
The notebook creates tests.csv with 20 question/keyword cases and runs them through the assistant. The recorded notebook run reported:
- Total tests: 20
- Passed: 15
- Failed: 5
- Pass percentage: 75%
The test checks whether the expected keyword appears in the response, so it is a basic evaluation rather than a full correctness assessment. The five failed cases in that run involved opening/closing-hour questions without a specified day and wording differences for delivery, Google Sheets, and in-store collection. Model responses can vary between runs.
Limitations
- The model requires a working Groq API key and internet access.
- Google Sheets requires Google authentication and spreadsheet permissions.
- ChromaDB is initialized with an in-memory client in this notebook; its collection may not persist after the runtime ends.
- Conversation memory uses InMemorySaver, so it is not permanent storage.
- Product stock is not connected to a live inventory system; the owner must verify stock.
- The CSV tests use keyword matching and may flag semantically correct answers as failures.
- This notebook is a learning/demo project, not a production-ready ordering system.
Future improvements
- Fix and rerun the five failing test cases.
- Add persistent ChromaDB storage.
- Add live stock checking and stronger order confirmation flow.
- Add structured logs and clearer error handling.
- Build a web interface for customers.
- Add more test cases and evaluate answer correctness beyond keywords.
License
Choose and add a license before publishing or reusing the project publicly.
