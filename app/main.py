from core.engine import LocalEngine
from memory.store import MemoryStore
from tools.web_search import WebSearchTool

engine = LocalEngine()
memory = MemoryStore()
search_tool = WebSearchTool()


while True:
    user_input = input("You: ").strip()
    if user_input.lower() in ("exit", "quit"):
        break
    if user_input.lower() == "/clear":
        memory.clear_history()
        print("Memory cleared.\n")
        continue
    if user_input.startswith("/search "):
        query = user_input[8:].strip()
        print("Searching...")
        search_results = search_tool.search(query)
        augmented_prompt = f"User question: {query}\n\nLive Web Search Results:\n{search_results}\n\nAnswer using these results."
        memory.add_message("user", augmented_prompt)

    else:
        memory.add_message("user", user_input)
        
    history = memory.get_recent_messages(limit=10)


    reply = engine.chat(history)
    memory.add_message("assistant", reply)

    print(f"AI: {reply}\n")
        