#typeddict is only for data representation but not for validation
#validation ke liye we use pydantic

from typing import TypedDict, Annotated, Literal, Optional
from dotenv import load_dotenv
from langchain_groq import ChatGroq
load_dotenv()
model = ChatGroq(model = "openai/gpt-oss-20b")

class Review(TypedDict):

    key_themes: Annotated[list, "Write all the key themes discussed in the review in a list"]
    summary: Annotated[str, "A brief summary of the review"]
    sentiment: Annotated[Literal["pos", "neg", "neu"], "Sentiment of the review"]
    pros: Annotated[Optional[list[str]], "Write all the pros inside a list"]
    cons: Annotated[Optional[list[str]], "Write all the cons inside a list"]
    name: Annotated[Optional[str], "Write the name of the reviewer"]  #optional means tabhi dikhayega jab explicitly mentioned hoga nhi to nhi dikhayega kyonki optional h

structured_model = model.with_structured_output(Review, method = "json_schema")

result = structured_model.invoke("The camera is amazing and battery lasts all day, but the phone is too heavy")

print(result)
print(result["sentiment"])
