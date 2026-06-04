from langchain_community.document_loaders import PyPDFLoader
# import langchain

loader = PyPDFLoader("python.pdf")
docs = loader.load()
print(type(docs))

print(docs[0].page_content)

print(docs[1].metadata)

### 