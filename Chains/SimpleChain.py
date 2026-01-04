from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatOpenAI(temperature=0)

Parser=StrOutputParser()
template1 = PromptTemplate(
    template="What is the capital of {input}?",
    input_variables=["input"],
)

chain=template1| model|Parser
result=chain.invoke({"input":"India"})

print(result)

chain.get_graph().print_ascii() #To visualize the chain
