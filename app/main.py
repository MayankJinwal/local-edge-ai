from core.engine import LocalEngine

engine = LocalEngine()

while True:
    user_input = input("You: ").strip()
    if user_input.lower() in ("exit", "quit"):
        break

    reply = engine.generate(user_input)
    
    print(f"AI: {reply}\n")
        