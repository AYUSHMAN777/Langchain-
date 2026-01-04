import os
# import requests
# from dotenv import load_dotenv

from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

# Load .env file
# load_dotenv()

# api_token = os.getenv("HUGGINGFACEHUB_API_TOKEN")
os.environ['HF_HOME']='D:/hugging_cache'


llm = HuggingFacePipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task='text-generation',
    pipeline_kwargs=dict(
        temperature=0.7,
        max_new_tokens=100,
    )
)

model = ChatHuggingFace(llm=llm)
result = model.invoke("What is capital of India")

print(result.content)
