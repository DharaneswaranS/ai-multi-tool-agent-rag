from agent import graph
from dotenv import load_dotenv
load_dotenv()
print("AI Agent Ready. Type 'exit' to stop.")

config = {"configurable": {"thread_id": "1"}}

while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    state = graph.invoke(
        {"messages": [{"role": "user", "content": user_input}]},
        config=config,
    )

    print("\nAgent:", state["messages"][-1].content)