from fastapi import APIRouter
from pydantic import BaseModel
from context.rag_service import answer_question

# Creating an API router
router = APIRouter()

# Defining the structure of the request sent to /ask
class QuestionRequest(BaseModel):
    question: str

# Health check endpoint
@router.get("/health")
def health_check():
    return {"status": "healthy"}

# Ask endpoint
@router.post("/ask")
def ask_question(request: QuestionRequest):
    # Runs the complete RAG pipeline
    result = answer_question(request.question)
    # Returns the generated answer and source information
    return {
        "answer": result["answer"],
        "sources": result["sources"],
    }