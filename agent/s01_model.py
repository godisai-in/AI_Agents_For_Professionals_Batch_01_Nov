"""Session 1: send messages to a chat model and read the reply."""

from langchain.messages import HumanMessage, SystemMessage
from stall import model

messages = [
    SystemMessage(
        "You are the assistant at a tea stall. Answer in one short sentence."
    ),
    HumanMessage("What goes well with a hot tea on a rainy day?"),
]
reply = model.invoke(messages)

print(type(reply).__name__)
print(reply.content)
print("input tokens:", reply.usage_metadata["input_tokens"])
print()
print("Without being told, does the model know our prices?")
print(
    model.invoke(
        "What does a coffee cost at our stall? Answer in one sentence."
    ).content
)
