"""Session 5: a checkpointer keeps one conversation per thread_id."""

from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from stall import model

PROMPT = "You are a friendly assistant at a tea stall. Answer in one short sentence."


def ask(agent, text, thread):
    config = {"configurable": {"thread_id": thread}}
    result = agent.invoke({"messages": [{"role": "user", "content": text}]}, config)
    print(f"[{thread}] {text}")
    print(
        f"    {result['messages'][-1].content}   ({len(result['messages'])} messages in this thread)"
    )


forgetful = create_agent(model, system_prompt=PROMPT)
print("WITHOUT a checkpointer")
ask(forgetful, "My name is Kumar.", "session-1")
ask(forgetful, "What is my name?", "session-1")

remembering = create_agent(model, system_prompt=PROMPT, checkpointer=InMemorySaver())
print()
print("WITH a checkpointer")
ask(remembering, "My name is Kumar.", "session-2")
ask(remembering, "What is my name?", "session-2")
ask(remembering, "What is my name?", "session-3")
