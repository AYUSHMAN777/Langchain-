from langchain import OpenaiAI
from dotenv import load_dotenv

load_dotenv()

llm=OpenaiAI(model='gpt-4')
result=llm("What is the capital of India?")
print(result)
