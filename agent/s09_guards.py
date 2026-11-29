"""Session 9: middleware that limits tool calls and asks a person before a risky action."""
from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware, ToolCallLimitMiddleware, wrap_tool_call
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command
from stall import model, show

ORDERS = {"A1": "2 tea", "A2": "1 coffee"}


@tool
def cancel_order(order_id: str) -> str:
    """Cancel an order by its id, for example A1. This cannot be undone."""
    return f"order {order_id} cancelled" if ORDERS.pop(order_id, None) else f"no order {order_id}"


@wrap_tool_call
def log_tool(request, handler):
    print(f"   [log] running {request.tool_call['name']} {request.tool_call['args']}")
    return handler(request)


agent = create_agent(
    model,
    tools=[cancel_order],
    system_prompt="You are the assistant at a tea stall. Use cancel_order to cancel orders. "
                  "Answer in one short sentence.",
    middleware=[
        ToolCallLimitMiddleware(run_limit=3),
        HumanInTheLoopMiddleware(interrupt_on={"cancel_order": True}),
        log_tool,
    ],
    checkpointer=InMemorySaver(),
)


def run(thread, order_id, decision):
    config = {"configurable": {"thread_id": thread}}
    print(f"== cancel {order_id}, the owner will {decision['type']}")
    result = agent.invoke({"messages": [{"role": "user", "content": f"Cancel order {order_id}."}]}, config)
    request = result["__interrupt__"][0].value["action_requests"][0]
    print("   paused before:", request["name"], request["args"])
    print("   orders now:", ORDERS)
    result = agent.invoke(Command(resume={"decisions": [decision]}), config)
    show(result["messages"])
    print("   orders after:", ORDERS)


if __name__ == "__main__":
    run("t1", "A1", {"type": "reject", "message": "The tea is already being made. Do not cancel."})
    print()
    run("t2", "A2", {"type": "approve"})
