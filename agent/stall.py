"""Shared pieces of the tea stall assistant: the model, the menu and two tools."""

from dotenv import load_dotenv
from langchain.tools import tool
from langchain_groq import ChatGroq

load_dotenv()

# Reads the key from the GROQ_API_KEY environment variable.
model = ChatGroq(model="openai/gpt-oss-20b", temperature=0)

MENU = {"tea": 12, "coffee": 20, "vada": 10, "bun": 15}

PROMPT = (
    "You are the assistant at a tea stall. Prices are in rupees. "
    "Always use a tool for prices and totals; never guess them. Answer in one short sentence."
)


@tool
def get_price(item: str) -> str:
    """Return the price of one menu item. item is a single name such as tea, coffee, vada or bun."""
    price = MENU.get(item.lower().rstrip("s"))
    return f"{item}: {price} rupees" if price else f"{item} is not on the menu"


@tool
def bill_total(items: list[str], quantities: list[int]) -> str:
    """Return the total bill. items and quantities are lists in the same order, e.g. ["tea"], [2]."""
    total = sum(
        MENU.get(i.lower().rstrip("s"), 0) * q for i, q in zip(items, quantities)
    )
    return f"total: {total} rupees"


def show(messages):
    """Print every message in a conversation, one line each."""
    for m in messages:
        calls = getattr(m, "tool_calls", None)
        text = (
            ", ".join(f"{c['name']}({c['args']})" for c in calls)
            if calls
            else " ".join(str(m.content).split())
        )
        print(f"{type(m).__name__:13} {text}")
