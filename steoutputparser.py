from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

llm = ChatHuggingFace(
    model_name="meta-llama/Llama-2-7b-chat-hf",
    task="text-generation"
    
)
model = ChatHuggingFace(llm=llm)


template1 = PromptTemplate(
    input_variables=["input"],
    template="You are a helpful assistant. Answer the following question: {input}",
)

template2 = PromptTemplate(
    input_variables=["input"],
    template="You are a helpful assistant. Answer the following question in detail: {input}",
)


prompt1 = template1.invoke({'input':'black holes'})
prompt2 = template2.invoke({'input':'What is the capital of India?'})


result = model.invoke(prompt1)

print("Result for prompt 1:", result)