from langchain.vectorstores import Chroma
from langchain.retrievers.multi_vector import MultiVectorRetriever
from src.embeddings.embedding_manager import get_embeddings
from src.config.settings import CHROMA_DB_PATH

def get_retriever():
    vectorstore = Chroma(
        persist_directory=CHROMA_DB_PATH,
        embedding_function=get_embeddings()
    )
    return MultiVectorRetriever(
        vectorstore=vectorstore,
        id_key="doc_id"
    )
