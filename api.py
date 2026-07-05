from fastapi import FastAPI
from pydantic import BaseModel
from src.search import RAGSearch
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

rag = RAGSearch()


class ChatRequest(BaseModel):
    question: str


@app.post("/chat")
def chat(request: ChatRequest):

    answer = rag.search_and_summarize(
        request.question,
        top_k=3
    )

    return {
        "answer": answer
    }