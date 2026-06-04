from langchain_community.document_loaders import WebBaseLoader

url = "https://scikit-learn.org/stable/index.html"
loader = WebBaseLoader(url)
docs = loader.load()

print(type(docs))
print(docs[0].page_content)