"""Session 6: trimming and summarising a conversation that keeps growing."""

from langchain.agents import create_agent
from langchain.agents.middleware import SummarizationMiddleware
from langchain.messages import AIMessage, HumanMessage, trim_messages
from langchain_core.messages.utils import count_tokens_approximately
from langgraph.checkpoint.memory import InMemorySaver
from stall import model, show

history = [
    HumanMessage("My name is Kumar and I am allergic to peanuts."),
    AIMessage("Noted, Kumar. No peanuts for you."),
    HumanMessage("I usually come at 7 in the morning."),
    AIMessage("See you at 7."),
    HumanMessage("Today I will sit outside."),
    AIMessage("Sure, there is a bench outside."),
]
print("approximate tokens in full history:", count_tokens_approximately(history))

print()
print("TRIMMED to the newest 40 tokens")
short = trim_messages(
    history,
    max_tokens=60,
    token_counter=count_tokens_approximately,
    strategy="last",
    start_on="human",
)
show(short)

agent = create_agent(
    model,
    system_prompt="You are the assistant at a tea stall. Answer in one short sentence.",
    middleware=[
        SummarizationMiddleware(
            model=model, trigger=("messages", 6), keep=("messages", 2)
        )
    ],
    checkpointer=InMemorySaver(),
)
result = agent.invoke(
    {"messages": history + [HumanMessage("What am I allergic to?")]},
    {"configurable": {"thread_id": "kumar"}},
)
print()
print("AFTER summarising")
for m in result["messages"]:
    print(f"--- {type(m).__name__}")
    print(m.content)
