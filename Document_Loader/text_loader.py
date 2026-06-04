from langchain_community.document_loaders import TextLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
prompt = PromptTemplate(
    template="What is summary for the following {text}",
    input_variables=["text"],
)

loader = TextLoader("example.txt", encoding="utf-8")

docs = loader.load()

print(type(docs))
print(len(docs))
print(type(docs[0]))
print(docs[0].metadata)
print(docs[0].page_content)

chain = prompt | model | StrOutputParser()

print(chain.invoke({"text": docs[0].page_content}))
