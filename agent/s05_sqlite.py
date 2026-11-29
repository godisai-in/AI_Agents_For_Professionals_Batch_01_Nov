"""Session 5: keep conversations on disk. Run it twice and watch the count grow."""

from langchain.agents import create_agent
from langgraph.checkpoint.sqlite import SqliteSaver
from stall import model

PROMPT = "You are a friendly assistant at a tea stall. Answer in one short sentence."
config = {"configurable": {"thread_id": "kumar"}}

with SqliteSaver.from_conn_string("chats.db") as saver:
    agent = create_agent(model, system_prompt=PROMPT, checkpointer=saver)
    before = len(agent.get_state(config).values.get("messages", []))
    # result = agent.invoke({"messages": [{"role": "user", "content": "One more visit from me."}]}, config)
    # result = agent.invoke(
    #     {"messages": [{"role": "user", "content": "My name is Jafer"}]}, config
    # )
    result = agent.invoke(
        {"messages": [{"role": "user", "content": "What is my name ? "}]}, config
    )
    print(result)
    print("messages before:", before, " after:", len(result["messages"]))
