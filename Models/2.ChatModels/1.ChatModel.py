from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

# Initialize the chat model
llm = ChatOpenAI(
    model="gpt-4o-mini",   # or "gpt-4o", "gpt-3.5-turbo"
    temperature=0,
    api_key="your_api_key_here"
)

# Send messages
messages = [
    SystemMessage(content="You are a helpful assistant."),
    HumanMessage(content="Write a hello world program in Python.")
]

# Invoke the model
response = llm.invoke(messages)

print(response.content)
