from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

llm = HuggingFacePipeline.from_model_id(
    model_id="Qwen/Qwen3-0.6B",
    task="text-generation",
    pipeline_kwargs={"max_new_tokens": 500},
)

model = ChatHuggingFace(llm=llm)
response = model.invoke("Explain Langchain")
print(response.content)

# from transformers import pipeline

# pipe = pipeline(
#     "text-generation",
#     model="Qwen/Qwen3-0.6B",
# )

# messages = [
#     {
#         "role": "user",
#         "content": "/no_think\nTell me a short joke about husbands."
#     }
# ]

# output = pipe(
#     messages,
#     max_new_tokens=50,
# )

# print(output[0]["generated_text"][-1]["content"])