"""Session 7: a store keeps facts about a customer across conversations."""
from dataclasses import dataclass

from langchain.agents import create_agent
from langchain.tools import ToolRuntime, tool
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.store.memory import InMemoryStore
from stall import model, show


@dataclass
class Customer:
    customer_id: str


@tool
def save_favourite(drink: str, runtime: ToolRuntime[Customer]) -> str:
    """Save the customer's favourite drink. Call this when they say what they like best."""
    runtime.store.put(("customers", runtime.context.customer_id), "favourite", {"drink": drink})
    return f"saved favourite: {drink}"


@tool
def read_favourite(runtime: ToolRuntime[Customer]) -> str:
    """Read the customer's saved favourite drink. Call this when they ask for the usual."""
    item = runtime.store.get(("customers", runtime.context.customer_id), "favourite")
    return f"favourite: {item.value['drink']}" if item else "no favourite saved yet"


store = InMemoryStore()
agent = create_agent(
    model,
    tools=[save_favourite, read_favourite],
    system_prompt="You are the assistant at a tea stall. Use the tools to save and read favourites. "
                  "Answer in one short sentence.",
    context_schema=Customer,
    checkpointer=InMemorySaver(),
    store=store,
)


def ask(text, thread, customer):
    print(f"== thread {thread}, customer {customer}")
    result = agent.invoke({"messages": [{"role": "user", "content": text}]},
                          {"configurable": {"thread_id": thread}}, context=Customer(customer))
    show(result["messages"])

store.delete({"thread_id": "c-101"})
ask("I like filter coffee best. Please remember that.", "monday", "c-101")
ask("Give me my usual. What is it?", "tuesday", "c-101")
ask("Give me my usual. What is it?", "wednesday", "c-202")
print()
print("in the store:", [(i.namespace, i.value) for i in store.search(("customers",))])
