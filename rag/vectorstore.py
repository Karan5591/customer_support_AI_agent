from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
import os
from dotenv import load_dotenv

load_dotenv()
os.getenv("OPENAI_API_KEY")

def load_vectorstore(file_path: str):
    embeddings = OpenAIEmbeddings()
    documents = []

    #Check if ector DB already exist
    if os.path.exists("faiss_index"):
        vectorstore= FAISS.load_local(
            "faiss_index",
            embeddings=embeddings,
            allow_dangerous_deserialization=True
        )
        return vectorstore

    for root, dirs, files in os.walk(file_path):
        for file in files:
            full_path = os.path.join(root, file)
            if file.lower().endswith(".pdf"):
                pdfdata = PyPDFLoader(full_path)
                documents.extend(pdfdata.load())
            elif file.lower().endswith(".docx"):
                docdata = Docx2txtLoader(full_path)
                documents.extend(docdata.load())
            elif file.lower().endswith(".txt"):
                txtdata = TextLoader(full_path)
                documents.extend(txtdata.load())

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    docs = text_splitter.split_documents(documents)

    
    vectorstore = FAISS.from_documents(docs, embeddings)
    
    return vectorstore