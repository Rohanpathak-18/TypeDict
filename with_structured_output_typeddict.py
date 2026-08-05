from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from typing import TypedDict

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task="text-generation"
)


# Chat Model
model = ChatHuggingFace(llm=llm)


#schema
class Review(TypedDict):
    sentiment: str
    summary: str
    
    
# Structured Output
structured_model =  model.with_structured_output(Review)

result = structured_model.invoke("""the hardware is great but the software is not good""")

print(result)
print(type(result))
print(result['summary'])