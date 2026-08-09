# import inspect
from dotenv import load_dotenv
import os
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

load_dotenv()


token = os.getenv("HUGGINGFACEHUB_API_TOKEN")

# print("Token exists:", token is not None)
# print("Token starts correctly:", token.startswith("hf_") if token else False)
# print(inspect.signature(HuggingFaceEndpoint))

llm = HuggingFaceEndpoint(
    repo_id="Groq/Llama-3-Groq-70B-Tool-Use",
    provider="featherless-ai",
    temperature=0.7,
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_API_TOKEN"),

)
model = ChatHuggingFace(llm=llm)
response = model.invoke("hello who are you?")
print(response.content)