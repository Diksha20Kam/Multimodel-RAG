from langchain_openai import ChatOpenAI
from langchain.schema import RunnablePassthrough
from src.retriever.multimodal_retriever import get_retriever
from src.rag.prompt import SYSTEM_PROMPT

llm = ChatOpenAI(model="gpt-4o")
retriever = get_retriever()

rag_chain = (
    {"context": retriever, "question": RunnablePassthrough()}
    | llm
)
