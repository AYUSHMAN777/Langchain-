from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

load_dotenv()

# Define the model
llm = HuggingFaceEndpoint(
    repo_id="google/gemma-2-2b-it",
    task="text-generation"
)

model = ChatHuggingFace(llm=llm)
# Define the Pydantic model
class Person(BaseModel):
    name: str = Field(description="The name of the person")
    age: int = Field(description="The age of the person")
    email: str = Field(description="The email address of the person")

parser = PydanticOutputParser(pydantic_model=Person)

template=PromptTemplate(
    template="Please provide the following information about a person:\n\nName: {name}\nAge: {age}\nEmail: {email} \n{format_instruction}",
    input_variables=['name', 'age', 'email'],
    partial_variables={'format_instruction':parser.get_format_instructions()}
)

prompt=template.invoke({
    'name': 'John Doe',
    'age': 30,
    'email': 'john.doe@example.com'
})
result=model.invoke(prompt)
finalresult=parser.parse(result)
print(finalresult)
