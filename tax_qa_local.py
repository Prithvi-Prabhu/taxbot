import os
import faiss
from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

load_dotenv()

def load_vectorstore():
    """Load the FAISS index and embedding model"""
    embeddings = HuggingFaceEmbeddings(
        model_name=os.getenv("EMBED_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
    )
    return FAISS.load_local("tax_bot_index", embeddings, allow_dangerous_deserialization=True)

vectorstore = load_vectorstore()

def get_answer(query):
    """Retrieve most relevant tax info from FAISS index"""
    docs = vectorstore.similarity_search(query, k=3)
    context = "\n\n".join([d.page_content for d in docs])
    
    response = f"✅ **Answer based on your query:**\n{context}\n\n📘 *This information is retrieved from your uploaded tax documents.*"
    return response

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
        print(get_answer(query))
    else:
        print("No query provided.")
