"""Session 2: give the model a tool and run the call yourself."""
from langchain.messages import HumanMessage
from stall import get_price, model

print("name:", get_price.name)
print("description:", get_price.description)
print("arguments:", get_price.args)
print()

with_tools = model.bind_tools([get_price])
messages = [HumanMessage("What does a coffee cost?")]
ai = with_tools.invoke(messages)
print("content:", repr(ai.content))
print("tool_calls:", [(c["name"], c["args"]) for c in ai.tool_calls])

messages.append(ai)
for call in ai.tool_calls:
    result = get_price.invoke(call)          # we run the function, not the model
    print("tool result:", result.content)
    messages.append(result)

print("final:", with_tools.invoke(messages).content)
