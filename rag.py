from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.tools import tool

INDEX_PATH = "faiss_index"

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = FAISS.load_local(
    INDEX_PATH,
    embeddings,
    allow_dangerous_deserialization=True
)

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 3}
)


@tool
def query_vector_db(query: str) -> str:
    """Search internal knowledge base using vector database."""
    docs = retriever.invoke(query)

    if not docs:
        return "No relevant documents found."

    return "\n\n".join([doc.page_content for doc in docs])