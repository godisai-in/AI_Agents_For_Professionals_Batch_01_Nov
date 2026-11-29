"""Session 8: let the agent search the stall's own notes."""
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_ollama import OllamaEmbeddings
from s08_retrieval_notes import NOTES
from stall import model, show

index = InMemoryVectorStore.from_texts(NOTES, OllamaEmbeddings(model="nomic-embed-text"))


@tool
def search_notes(question: str) -> str:
    """Search the stall's notes about hours, holidays, offers, payment and parcels."""
    return "\n".join(doc.page_content for doc in index.similarity_search(question, k=2))


print("SEARCH on its own: Can I pay by card?")
for doc, score in index.similarity_search_with_score("Can I pay by card?", k=2):
    print(f"  {score:.3f}  {doc.page_content}")

agent = create_agent(model, tools=[search_notes], system_prompt=(
    "You are the assistant at a tea stall. For any question about the stall, call search_notes and answer "
    "only from what it returns. If the notes do not say, reply that you do not know. Answer in one short sentence."))

for question in ["Can I pay by card?", "Are you open on Sunday?", "Do you have free wifi?"]:
    print()
    show(agent.invoke({"messages": [{"role": "user", "content": question}]})["messages"])
