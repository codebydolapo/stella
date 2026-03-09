import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver # Memory helper
from dotenv import load_dotenv

load_dotenv()

@tool
def robust_calculator(expression: str) -> str:
    """Evaluates mathematical expressions. Example: '2 + 2'"""
    try:
        return f"Result: {eval(expression)}"
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    # 1. Initialize Model & Tools
    model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
    tools = [robust_calculator]
    
    # 2. Setup Memory (The Checkpointer)
    memory = MemorySaver()
    
    system_message = SystemMessage(content="You are Stella, a witty AI assistant.")

    # 3. Create Agent with Memory
    # The 'checkpointer' is what enables persistence!
    agent_executor = create_react_agent(
        model, 
        tools, 
        state_modifier=system_message,
        checkpointer=memory
    )

    # 4. Configuration (This is where you set the 'Thread')
    # Use a consistent thread_id to keep the memory alive
    config = {"configurable": {"thread_id": "portfolio-user-1"}}

    print("--- Stella: Persistent Version ---")
    
    while True:
        user_input = input("\nYou: ").strip()
        if user_input.upper() == "QX": break

        print("\nStella: ", end="", flush=True)

        # Pass the 'config' here so the agent knows which memory thread to use
        for chunk in agent_executor.stream(
            {"messages": [HumanMessage(content=user_input)]}, 
            config=config
        ):
            if "agent" in chunk:
                for message in chunk["agent"]["messages"]:
                    if message.content:
                        print(message.content, end="", flush=True)
        print()

if __name__ == "__main__":
    main()