from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
load_dotenv()
import os
# from langchain.chat_models import init_chat_model

# model = init_chat_model(
#     "mistral-small-latest",
#     model_provider="mistralai",
#     api_key=os.getenv("MISTRAL_API_KEY")
# )

# print(model)
# # response = model.invoke("What is LangChain?")
# 
# print(response.content)

# quickstart.py
# from mistralai.client import Mistral

# client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

# response = client.chat.complete(
#     model="mistral-small-latest",
#     messages=[
#         {"role": "user", "content": "What is Mistral AI?"}
#     ],
# )

# print(response.choices[0].message.content)

model = ChatMistralAI(
    model="mistral-small-latest",
    temperature=0,
    max_tokens=20
)

response = model.invoke("tell me some joke")
print(response.content)