from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader


text = """This is a long text that needs to be split into smaller chunks based on a specified length. The TextSplitter class can be used to achieve this by defining the desired chunk size and overlap between chunks. Classification
The Ridge regressor has a classifier variant: RidgeClassifier. This classifier first converts binary targets to {-1, 1} and then treats the problem as a regression task, optimizing the same objective as above. The predicted class corresponds to the sign of the regressor’s prediction. For multiclass classification, the problem is treated as multi-output regression, and the predicted class corresponds to the output with the highest value.

It might seem questionable to use a (penalized) Least Squares loss to fit a classification model instead of the more traditional logistic or hinge losses. However, in practice, all those models can lead to similar cross-validation scores in terms of accuracy or precision/recall, while the penalized least squares loss used by the RidgeClassifier allows for a very different choice of the numerical solvers with distinct computational performance profiles.

The RidgeClassifier can be significantly faster than e.g. LogisticRegression with a high number of classes because it can compute the projection matrix 
 only once.

This classifier is sometimes referred to as a Least Squares Support Vector Machine with a linear kernel.

"""

# load = PyPDFLoader("C:\\Users\\tiwar\\OneDrive\\Desktop\\RAG\\Document_Loader\\Book\\2019-Geron-Hands-on ML in Python-Tensorflow.pdf")
# pages = load.load()


splitter = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=0)
chunks = splitter.split_text(text)

print(chunks)
print(len(chunks))