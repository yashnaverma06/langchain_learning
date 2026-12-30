from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

#low temperature version
deterministic_model = ChatGroq(model = "openai/gpt-oss-20b", temperature = 0)

#high temperature = more imagination, varied, more creative
creative_model = ChatGroq(model = "openai/gpt-oss-20b", temperature = 1.3, max_tokens = 300)

print("Low temperature(factual answer): ")
result1 = deterministic_model.invoke("Suggest 5 Indian Male names")
print(result1.content)

print("\nHigh temperature(creative answer): ")
result2 = creative_model.invoke("Suggest 5 Indian male names starting with an 'S'")
print(result2.content)

model = ChatGroq(model = "openai/gpt-oss-20b")

result = model.invoke("What is the capital of India?")
print(result.content)