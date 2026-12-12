from core.engine import LocalEngine
from memory.store import MemoryStore

engine = LocalEngine()
memory = MemoryStore()


while True:
    user_input = input("You: ").strip()
    if user_input.lower() in ("exit", "quit"):
        break
    memory.add_message("user", user_input)
    history = memory.get_recent_messages(limit=10)


    reply = engine.chat(history)
    memory.add_message("assistant", reply)

    print(f"AI: {reply}\n")
        