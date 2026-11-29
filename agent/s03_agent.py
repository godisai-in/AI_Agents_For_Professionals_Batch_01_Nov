"""Session 3: create_agent runs the model and tool loop for you."""

from langchain.agents import create_agent
from stall import PROMPT, bill_total, get_price, model, show

agent = create_agent(model, tools=[get_price, bill_total], system_prompt=PROMPT)

result = agent.invoke(
    {
        "messages": [
            {"role": "user", "content": "What is the total for 2 pencil and 1 coffee?"}
        ]
    }
)
show(result["messages"])
print()
result = agent.invoke(
    {"messages": [{"role": "user", "content": "Do you have pizza? What does it cost?"}]}
)
show(result["messages"])
