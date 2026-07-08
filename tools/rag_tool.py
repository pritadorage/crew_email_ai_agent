import os

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from dotenv import load_dotenv

# LOAD ENV VARIABLES
load_dotenv()

# CREATE EMBEDDINGS
embedding = OpenAIEmbeddings(
    api_key=os.getenv("OPENAI_API_KEY")
)

vectordb = Chroma(
    persist_directory="./db",
    embedding_function=embedding
)

retriever = vectordb.as_retriever()

def search_company_knowledge(query):

    docs = retriever.invoke(query)

    results = []

    for doc in docs[:3]:
        results.append(doc.page_content)

    return "\n".join(results)