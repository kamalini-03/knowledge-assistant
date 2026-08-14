from fastapi import FastAPI
from api.routes import router
# Creating the FastAPI application
app = FastAPI(
    title="Knowledge Assistant",
    description="A document-based question answering API using RAG and Gemini.",
    version="1.0.0",
)

# Registers the API routes
app.include_router(router)