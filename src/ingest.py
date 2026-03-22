import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from langchain_postgres import PGVector
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()

def valid_env():
    for k in ("OPENAI_EMBEDDING_MODEL","PGVECTOR_URL","PGVECTOR_COLLECTION", "PDF_NAME"):
        if not os.getenv(k):
            raise Exception(f"Missing environment variable: {k}")

def get_pdf_name():
    return str(Path(__file__).parent.parent / os.getenv("PDF_NAME"))

def generate_documents(doc):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000, 
        chunk_overlap=150).split_documents(doc)
    
    return [
        Document(
            page_content=d.page_content,
            metadata={k: v for k, v in d.metadata.items() if v not in ("", None)}
        )
        for d in splitter
    ]

def store_in_db(enrichedDocuments):
    ids = [f"doc-{i}" for i in range(len(enrichedDocuments))]
    
    embeddings = OpenAIEmbeddings(model=os.getenv("OPENAI_EMBEDDING_MODEL"))
    store = PGVector(
        embeddings=embeddings,
        collection_name=os.getenv("PGVECTOR_COLLECTION"),
        connection=os.getenv("PGVECTOR_URL"),
        use_jsonb=True,
    )
    
    store.add_documents(documents=enrichedDocuments, ids=ids)

def ingest_pdf():
    valid_env()

    pdf_content = PyPDFLoader(get_pdf_name()).load()
    documents = generate_documents(pdf_content)
    store_in_db(documents)

if __name__ == "__main__":
    ingest_pdf()