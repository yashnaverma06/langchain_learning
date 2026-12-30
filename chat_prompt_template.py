from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.messages import SystemMessage, HumanMessage
#Yaha tuple ("system", "...") use hua hai. SystemMessage(...) wala tareeka placeholders ko fill nahi karta.

chat_template = ChatPromptTemplate([
    ("system", "You are a helpful {domain} expert"),
    ("human", "Explain in simple terms, what is {topic}"),
])

prompt = chat_template.invoke({"domain": "cricket", "topic": "dusra"})

print(prompt)