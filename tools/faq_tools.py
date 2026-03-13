from langchain.tools import tool
from rag.vectorstore import load_vectorstore

vectorstore = load_vectorstore("data")

@tool
def faq_search(query:str)-> str:
    """
    Search company FAQ
    """

    docs = vectorstore.similarity_search(query, k=2)
    return docs[0].page_content