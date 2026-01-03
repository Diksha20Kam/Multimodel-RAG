from fastapi import FastAPI
from src.rag.rag_chain import rag_chain

app = FastAPI(title="Multi-Modal RAG")

@app.post("/query")
def query(question: str):
    result = rag_chain.invoke(question)
    return {"answer": result.content}
