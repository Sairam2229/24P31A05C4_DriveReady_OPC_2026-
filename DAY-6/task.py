"""
Day 6 – Workflows, Planning and LangGraph
Sweet Crumbs Home Bakery AI workflow.

Setup:
  pip install -r requirements.txt
  Set GROQ_API_KEY in your environment, then run:
  python task.py

For Google Colab, store GROQ_API_KEY in Colab Secrets and run the notebook cells
from the README. This script is designed for local execution.
"""

import os
from typing import TypedDict
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain.tools import tool
from langgraph.graph import StateGraph, START, END

MENU = {
    "plum cake": 500,
    "chocolate cake": 650,
    "cupcake": 80,
}

BAKERY_FACTS = """
Sweet Crumbs Home Bakery facts:
- Plum cake costs Rs 500.
- Chocolate cake costs Rs 650.
- Cupcake costs Rs 80.
- Monday to Saturday: 9 AM to 8 PM.
- Sunday: 10 AM to 6 PM.
- Eggless versions are available for all listed cakes.
- Orders require 24 hours' notice.
- Home delivery must be checked with the owner.
- Bulk discounts require owner approval.
- If a fact is not listed, ask the customer to contact the owner.
"""

if not os.getenv("GROQ_API_KEY"):
    raise RuntimeError(
        "GROQ_API_KEY is missing. Set it as an environment variable before running."
    )

llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
    temperature=0,
    max_retries=3,
)

@tool
def get_price(item: str, qty: int = 1) -> str:
    """Calculate the price for a listed bakery item and quantity."""
    item = item.lower().strip()
    if qty < 1:
        return "Quantity must be at least 1."
    if item not in MENU:
        return f"Item not found. Available items: {', '.join(MENU.keys())}."
    return f"{qty} {item}(s) cost Rs {MENU[item] * qty}."

@tool
def is_open(day: str) -> str:
    """Check bakery opening hours for a weekday or Sunday."""
    day = day.lower().strip()
    if day == "sunday":
        return "The bakery is open from 10 AM to 6 PM on Sunday."
    if day in {"monday", "tuesday", "wednesday", "thursday", "friday", "saturday"}:
        return f"The bakery is open from 9 AM to 8 PM on {day.title()}."
    return "Please provide a valid day of the week."

@tool
def search_faq(question: str) -> str:
    """Return the bakery facts relevant to a customer question."""
    return BAKERY_FACTS

orders = []

@tool
def log_order(name: str, item: str, qty: int, pickup_date: str) -> str:
    """Save an order to the in-memory demo order list after details are supplied."""
    name = name.strip()
    item = item.lower().strip()
    pickup_date = pickup_date.strip()
    if not name:
        return "Customer name is required."
    if item not in MENU:
        return f"Invalid item. Available items: {', '.join(MENU.keys())}."
    if qty < 1:
        return "Quantity must be at least 1."
    if not pickup_date:
        return "Pickup date is required."
    total = MENU[item] * qty
    record = {
        "name": name,
        "item": item,
        "qty": qty,
        "pickup_date": pickup_date,
        "total": total,
    }
    orders.append(record)
    return f"Demo order saved: {name}, {qty} {item}, pickup {pickup_date}, total Rs {total}."

faq_agent = create_agent(
    model=llm,
    tools=[get_price, is_open, search_faq],
    system_prompt=(
        "You are the FAQ assistant for Sweet Crumbs Home Bakery. "
        "Use get_price for prices, is_open for hours, and search_faq for policies. "
        "Never invent facts. If information is not available, advise contacting the owner. "
        "Keep answers short and friendly."
    ),
)

order_agent = create_agent(
    model=llm,
    tools=[get_price, log_order],
    system_prompt=(
        "You are the order assistant for Sweet Crumbs Home Bakery. "
        "Collect the customer's name, listed item, quantity, and pickup date. "
        "If any detail is missing, ask a follow-up question. "
        "Before saving, ask the customer to explicitly confirm the complete order. "
        "Only call log_order after the customer explicitly confirms. "
        "Never invent missing details. Keep replies concise."
    ),
)

class BakeryState(TypedDict, total=False):
    message: str
    intent: str
    reply: str

def classify_message(message: str) -> str:
    """Simple text classification; avoids structured-output tool-call errors."""
    prompt = f"""
Classify the customer message into exactly one category:
order = customer wants to order, book, reserve, or buy bakery items
faq = asks about prices, hours, policies, products, or bakery facts
other = greeting, thanks, or unrelated message

Return only one word: order, faq, or other.
Message: {message}
"""
    response = llm.invoke(prompt)
    result = response.content.strip().lower()
    # Match complete category words rather than arbitrary substrings.
    first = result.split()[0].strip(".,:;!`'\"") if result else ""
    if first in {"order", "faq", "other"}:
        return first
    if "order" in result:
        return "order"
    if "faq" in result:
        return "faq"
    return "other"

def classify_node(state: BakeryState) -> dict:
    return {"intent": classify_message(state["message"])}

def agent_reply(agent, message: str) -> str:
    result = agent.invoke({"messages": [{"role": "user", "content": message}]})
    content = result["messages"][-1].content
    return content if isinstance(content, str) else str(content)

def faq_node(state: BakeryState) -> dict:
    return {"reply": agent_reply(faq_agent, state["message"])}

def order_node(state: BakeryState) -> dict:
    return {"reply": agent_reply(order_agent, state["message"])}

def other_node(state: BakeryState) -> dict:
    return {
        "reply": (
            "Hello! Welcome to Sweet Crumbs Home Bakery. "
            "I can help with product prices, opening hours, and orders."
        )
    }

def route(state: BakeryState) -> str:
    return state["intent"]

builder = StateGraph(BakeryState)
builder.add_node("classify", classify_node)
builder.add_node("faq", faq_node)
builder.add_node("order", order_node)
builder.add_node("other", other_node)
builder.add_edge(START, "classify")
builder.add_conditional_edges(
    "classify",
    route,
    {"faq": "faq", "order": "order", "other": "other"},
)
builder.add_edge("faq", END)
builder.add_edge("order", END)
builder.add_edge("other", END)
graph = builder.compile()

def main():
    print("Sweet Crumbs Home Bakery AI workflow")
    print("Type 'exit' to quit.\n")
    while True:
        message = input("Customer: ").strip()
        if message.lower() in {"exit", "quit", "stop"}:
            print("Thank you for visiting Sweet Crumbs Home Bakery!")
            break
        if not message:
            continue
        try:
            result = graph.invoke({"message": message})
            print(f"Intent: {result.get('intent', 'unknown')}")
            print(f"Assistant: {result.get('reply', '')}\n")
        except Exception as exc:
            print(f"Sorry, an error occurred: {type(exc).__name__}: {exc}\n")

if __name__ == "__main__":
    main()
