from langchain_core.messages import HumanMessage
from langchain_community.chat_models import ChatOllama
from langchain.tools import Tool
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

load_dotenv()

def main():
    model = ChatOllama(model="llama3")
    tools = []
    agent_executor = create_react_agent(model, tools) 

    print("Welcome to the React Agent!")
    print("Type 'exit' to quit the program.")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == 'exit':
            break

        print("Processing your request..." , end=' ')
        for chunk in agent_executor.stream(
            {"messages": [HumanMessage(content=user_input)]}
        ):
            if "agent" in chunk and "messages" in chunk["agent"]:
                for messages in chunk["agent"]["messages"]:
                    print(messages.content, end='', flush=True)
        print() 

if __name__ == "__main__":
    main()
