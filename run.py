from ai_agent.agent import run_agent

print("🚗 Car AI Ready!")

while True:
    user_input = input("\nYou: ")

    # Exit condition (optional but useful)
    if user_input.lower() in ["exit", "quit"]:
        print("👋 Exiting Car AI. Goodbye!")
        break

    try:
        response = run_agent(user_input)
        print("\nAI:", response)

    except Exception as e:
        print("\n❌ Error:", str(e))