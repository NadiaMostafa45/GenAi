from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import CharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings

def load_vector_db():
    docs = []

    docs.extend(TextLoader("data/file1.txt").load())
    docs.extend(TextLoader("data/file2.txt").load())

    splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    docs = splitter.split_documents(docs)

    return FAISS.from_documents(docs, OpenAIEmbeddings())