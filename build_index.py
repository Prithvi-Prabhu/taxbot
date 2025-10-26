import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

load_dotenv()

data_path = "data"
docs = []

for file_name in os.listdir(data_path):
    if file_name.endswith(".pdf"):
        pdf_path = os.path.join(data_path, file_name)
        print(f"Loading: {pdf_path}")
        loader = PyPDFLoader(pdf_path)
        pdf_docs = loader.load()
        docs.extend(pdf_docs)

print(f"✅ Loaded {len(docs)} pages.")

splitter = RecursiveCharacterTextSplitter(chunk_size=1500, chunk_overlap=100)
chunks = splitter.split_documents(docs)
print(f"✅ Split into {len(chunks)} chunks.")

embeddings = HuggingFaceEmbeddings(model_name=os.getenv("EMBED_MODEL", "sentence-transformers/all-MiniLM-L6-v2"))
vectorstore = FAISS.from_documents(chunks, embeddings)
vectorstore.save_local("tax_bot_index")

print("✅ Index built and saved to 'tax_bot_index/'")
