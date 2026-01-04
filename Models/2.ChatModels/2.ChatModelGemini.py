import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage

# Load environment variables from .env file
load_dotenv()

# Get API key from environment
google_api_key = os.getenv("GOOGLE_API_KEY")

# Initialize Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-pro",   # or "gemini-1.5-flash"
    google_api_key=google_api_key,
    temperature=0
)

# Messages
messages = [
    SystemMessage(content="You are a helpful assistant."),
    HumanMessage(content="Capital of India.")
]

# Invoke model
response = llm.invoke(messages)

print(response.content)
