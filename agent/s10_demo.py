"""Session 10: replay a short conversation through the capstone assistant."""
from s10_stall_chat import build_agent, reply

agent = build_agent()
for text in ["What does a coffee cost?",
             "Total for 2 coffee and 3 vada?",
             "Can I pay by card?",
             "I like coffee best, remember that.",
             "What is my usual?"]:
    print("you>  ", text)
    reply(agent, text)
