from typing import TypedDict

from langgraph.graph import StateGraph,END
from langchain_groq import ChatGroq

from sentence_transformers import SentenceTransformer

import faiss
import numpy as np

with open("notes.txt", "r", encoding="utf-8") as f:
    data = f.readlines()

embeddings = SentenceTransformer('all-MiniLM-L6-v2')
vectors = embeddings.encode(data)

dimension = vectors.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(vectors))

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.7
)
class State(TypedDict):
    user_input: str
    context: str
    answer: str

def retrieve_context(state: State):
    question=state['user_input']
    query_embedding = embeddings.encode([question])

    D, I = index.search(query_embedding, k=3)

    retrived_docs=[]
    for i in I[0]:

        retrived_docs.append(data[i])   
    context="\n".join(retrived_docs) 
    return {
        "context": context
    }

def generate_answer(state: State):
    question=state['user_input']
    context=state['context']
    prompt=f"""Answer the question based on the following context:
    Context:{context}
    Question:{question}
"""
    response=llm.invoke(prompt)
    return {
        "answer": response.content
    }

builder=StateGraph(State)

builder.add_node("retrieve_context", retrieve_context)
builder.add_node("generate_answer", generate_answer)
builder.set_entry_point("retrieve_context")
builder.add_edge("retrieve_context", "generate_answer")
builder.add_edge("generate_answer", END)
graph=builder.compile()

print("Langgraph RAG Chatbot Started")

while True:
    user_question = input("\nYou: ")
    if user_question.lower() in ["exit", "quit"]:
        print("Exiting chatbot. Goodbye!")
        break
    result=graph.invoke({"user_input": user_question})

    print(f"Chatbot: {result['answer']}")