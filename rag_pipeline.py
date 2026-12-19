import os
import streamlit as st

from pathlib import Path
from dotenv import load_dotenv

from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough


# 1. Configure project path

BASE_DIR = Path(__file__).resolve().parent


# 2. Load Groq API key

load_dotenv(BASE_DIR / ".env")

groq_api_key = os.getenv("GROQ_API_KEY")

# Streamlit Cloud API key

if not groq_api_key:
    try:
        groq_api_key = st.secrets["GROQ_API_KEY"]
    except (KeyError, FileNotFoundError):
        groq_api_key = None

if not groq_api_key:
    raise ValueError(
        "GROQ_API_KEY not found. Configure .env or Streamlit Secrets."
    )

print("API key loaded successfully")


# 3. Configure dataset path

data_path = BASE_DIR / "student_handbook_data"

if not data_path.is_dir():
    raise FileNotFoundError(
        f"Dataset folder not found: {data_path}"
    )


# 4. Load documents

loader = DirectoryLoader(
    str(data_path),
    glob="**/*.md",
    loader_cls=TextLoader,
    loader_kwargs={"encoding": "utf-8"},
    show_progress=True
)

documents = loader.load()

if not documents:
    raise ValueError("No Markdown documents found")

print("Documents loaded:", len(documents))


# 5. Text splitting

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=700,
    chunk_overlap=120,
    separators=["\n\n", "\n", ". ", " ", ""]
)

chunks = text_splitter.split_documents(documents)

print("Total chunks:", len(chunks))


# 6. Create embedding model

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    model_kwargs={"device": "cpu"},
    encode_kwargs={"normalize_embeddings": True}
)

print("Embedding model loaded successfully")


# 7. Create Chroma vector database

vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embedding_model,
    collection_name="student_handbook_rag"
)

print("Vector database created successfully")


# 8. Create retriever

retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 4}
)

print("Retriever created successfully")


# 9. Initialize Groq LLM

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=groq_api_key,
    temperature=0,
    max_tokens=1200
)

print("LLM initialized successfully")


# 10. Create prompt template

prompt = ChatPromptTemplate.from_template("""
You are an AI-powered Student Handbook Assistant
for Northstar Institute of Technology.

Answer the user's question using ONLY the provided context.

Do not use outside knowledge.

If the answer is not available in the context, say:

"The supplied handbook documents do not contain this information."

Provide simple, clear and accurate answers.

Do not invent information.

Context:
{context}

Question:
{question}

Answer:
""")


# 11. Format retrieved documents

def format_docs(docs):

    return "\n\n".join(
        f"Source: {doc.metadata.get('source', 'Unknown')}\n"
        f"Content: {doc.page_content}"
        for doc in docs
    )


# 12. Build RAG chain using LCEL

rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | prompt
    | llm
    | StrOutputParser()
)

print("RAG chain created successfully")


# 13. Generate answer with source documents

def ask_handbook(question, k=4):

    docs = vector_store.similarity_search(
        question,
        k=k
    )

    context = format_docs(docs)

    answer = (
        prompt
        | llm
        | StrOutputParser()
    ).invoke({
        "context": context,
        "question": question
    })

    sources = sorted({
        Path(
            doc.metadata.get("source", "Unknown")
        ).name
        for doc in docs
    })

    return answer, sources, docs


# 14. Test RAG pipeline

if __name__ == "__main__":

    question = "What is the minimum attendance requirement?"

    answer, sources, evidence = ask_handbook(question)

    print("\nQuestion:", question)
    print("\nAnswer:", answer)
    print("\nSources:", sources)