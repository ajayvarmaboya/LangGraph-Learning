from langchain_groq import ChatGroq


model = ChatGroq(
    model="llama-3.3-70b-versatile"
)

print("AI ChatBot Started")

while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        print("ChatBot Stopped")
        break

    response = model.invoke(question)

    print("\nBot:", response.content)