from typing import TypedDict

from langgraph.graph import StateGraph, END
from langchain_groq import ChatGroq


# LLM
model = ChatGroq(
    model="llama-3.3-70b-versatile"
)


# State
class ChatState(TypedDict):

    message: str

    response: str


# Node
def chatbot_node(state: ChatState):

    user_message = state["message"]

    ai_response = model.invoke(user_message)

    return {
        "response": ai_response.content
    }


# Build graph
builder = StateGraph(ChatState)

builder.add_node(
    "chatbot",
    chatbot_node
)

builder.set_entry_point("chatbot")

builder.add_edge(
    "chatbot",
    END
)

graph = builder.compile()


# Chat loop
print("LangGraph ChatBot Started")

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    result = graph.invoke({
        "message": user_input
    })

    print("\nBot:", result["response"])