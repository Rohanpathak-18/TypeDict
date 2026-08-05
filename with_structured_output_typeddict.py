from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task="text-generation"
)

model = ChatHuggingFace(llm=llm)

class Review(BaseModel):
    sentiment: str = Field(description="The sentiment of the review")
    summary: str = Field(description="A brief summary of the review")

structured_model = model.with_structured_output(Review)

result = structured_model.invoke(
    "The hardware is great but the software is not good."
)

print(result)
print(result.sentiment)
print(result.summary)