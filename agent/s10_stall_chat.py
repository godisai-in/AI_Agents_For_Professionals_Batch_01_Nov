"""Session 10: the whole assistant as a terminal chat with streaming. Type bye to leave."""
from dataclasses import dataclass

from langchain.agents import create_agent
from langchain.agents.middleware import SummarizationMiddleware, ToolCallLimitMiddleware
from langchain.tools import ToolRuntime, tool
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_ollama import OllamaEmbeddings
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.store.memory import InMemoryStore
from stall import PROMPT, bill_total, get_price, model

NOTES = [
    "Opening hours: the stall is open from 6 in the morning to 9 at night, Monday to Saturday.",
    "Holiday: the stall is closed on Sunday.",
    "Payment: we accept cash and UPI. We do not accept cards.",
]


@dataclass
class Customer:
    customer_id: str


@tool
def save_favourite(drink: str, runtime: ToolRuntime[Customer]) -> str:
    """Save the customer's favourite drink. Call this only when they say what they like best."""
    runtime.store.put(("customers", runtime.context.customer_id), "favourite", {"drink": drink})
    return f"saved favourite: {drink}"


@tool
def read_favourite(runtime: ToolRuntime[Customer]) -> str:
    """Read the customer's saved favourite drink. Call this when they ask for the usual."""
    item = runtime.store.get(("customers", runtime.context.customer_id), "favourite")
    return f"favourite: {item.value['drink']}" if item else "no favourite saved yet"


def build_agent():
    index = InMemoryVectorStore.from_texts(NOTES, OllamaEmbeddings(model="nomic-embed-text"))

    @tool
    def search_notes(question: str) -> str:
        """Search the stall's notes about opening hours, holidays and payment."""
        return "\n".join(doc.page_content for doc in index.similarity_search(question, k=2))

    return create_agent(
        model,
        tools=[get_price, bill_total, search_notes, save_favourite, read_favourite],
        system_prompt=PROMPT + " Use search_notes for questions about the stall.",
        middleware=[
            SummarizationMiddleware(model=model, trigger=("messages", 20), keep=("messages", 6)),
            ToolCallLimitMiddleware(run_limit=4),
        ],
        context_schema=Customer,
        checkpointer=InMemorySaver(),
        store=InMemoryStore(),
    )


def reply(agent, text, thread="today", customer="c-101"):
    """Stream one turn: announce each tool call, then print the answer as it arrives."""
    stream = agent.stream(
        {"messages": [{"role": "user", "content": text}]},
        {"configurable": {"thread_id": thread}},
        context=Customer(customer),
        stream_mode=["updates", "messages"],
    )
    print("stall> ", end="", flush=True)
    for mode, data in stream:
        if mode == "updates" and "model" in data:
            for message in data["model"]["messages"]:
                for call in message.tool_calls:
                    print(f"({call['name']}) ", end="", flush=True)
        elif mode == "messages":
            chunk, meta = data
            if meta.get("langgraph_node") == "model" and chunk.content:
                print(chunk.content, end="", flush=True)
    print()


def main():
    agent = build_agent()
    while True:
        try:
            text = input("you> ").strip()
        except EOFError:
            break
        if text.lower() == "bye":
            break
        if text:
            reply(agent, text)


if __name__ == "__main__":
    main()
