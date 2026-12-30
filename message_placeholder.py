from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from model import model

chat_template = ChatPromptTemplate([
    ("system", "You are a helpful customer support agent"),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{query}"),
])

chat_history = []
with open("chat_history.txt") as f:
    for line in f:
        role, text = line.strip().split("|", 1)
        chat_history.append((role, text))

prompt = chat_template.invoke({"chat_history": chat_history, "query": "Where is my refund?"})
print(prompt)                          # final messages list dekhne ke liye
print(model.invoke(prompt).content)    # video me sirf print kiya tha, ye bonus hai