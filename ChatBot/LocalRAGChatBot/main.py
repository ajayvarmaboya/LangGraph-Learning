from langchain_groq import ChatGroq
from sentence_transformers import SentenceTransformer

import faiss
import numpy as np


# Load notes
with open("notes.txt", "r", encoding="utf-8") as file:

    documents = file.readlines()


# Embedding model
embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


# Create embeddings
document_embeddings = embedding_model.encode(
    documents
)


# Vector DB
dimension = document_embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(np.array(document_embeddings))


# LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile"
)


# Retrieval
def retrieve(query):

    query_embedding = embedding_model.encode(
        [query]
    )

    distances, indices = index.search(
        np.array(query_embedding),
        k=2
    )

    retrieved_docs = []

    for i in indices[0]:

        retrieved_docs.append(
            documents[i]
        )

    return "\n".join(retrieved_docs)


# Chat loop
print("Local RAG ChatBot Started")


while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        break

    context = retrieve(question)

    prompt = f"""
Answer the question using the context below.

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    print("\nBot:", response.content)