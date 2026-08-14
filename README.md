# Knowledge Assistant

Building an AI-based Knowledge Assistant using FastAPI, Retrieval-Augmented Generation (RAG), an LLM, and a small set of reference documents.
The application accepts a user question, retrieves relevant information from the reference documents, and uses the retrieved context to generate an answer using the LLM(Gemini).

## Project Structure

knowledge_assistant/
│
├── api/
│   ├── __init__.py
│   ├── main.py
│   └── routes.py
│
├── context/
│   ├── documents/
│   │   └── employee_handbook.pdf
│   ├── chunker.py
│   ├── context_builder.py
│   ├── embedding.py
│   ├── indexer.py
│   ├── pdf_loader.py
│   ├── rag_service.py
│   ├── reranker.py
│   ├── retriever.py
│   |── text_cleaner.py
│   └── vector_store.py
│
├── evaluation/
│   ├── evaluate_prompts.py
│   ├── expected_answers.py
│   ├── prompt_evaluation.csv
│   ├── prompt_summary.csv
│   ├── prompt_test_results.csv
|   ├── prompt_versions.md
│   ├── run_prompt_tests.py
│   └── test_questions.csv
│
├── llm/
│   ├── __init__.py
│   └── gemini.py
│
├── prompts/
│   ├── prompt_v1.py
│   ├── prompt_v2.py
│   └── prompt_v3.py
│
├── vector_store/
│   ├── chunks.json
│   └── index.faiss
│
├── .dockerignore
├── .env
├── .gitignore
├── Dockerfile
├── README.md
└── requirements.txt

## Local Setup

### 1. Create and activate a virtual environment
Windows PowerShell:

python -m venv .venv
.\.venv\Scripts\Activate.ps1

### 2. Install dependencies

pip install -r requirements.txt

### 3. Configure the Gemini API key

Create a .env file in the project root:

GEMINI_API_KEY=your_api_key_here

The API key is read through an environment variable and is not hardcoded
in the application.

Do not commit .env to Git.

### 4. Run the API locally

uvicorn api.main:app --reload --port 8000

Open the FastAPI documentation:

http://localhost:8000/docs


## Docker

### Build the image

docker build -t knowledge-assistant .

### Run the container

docker run --name knowledge-assistant-container --env-file .env -p 8000:8000 knowledge-assistant

The application will be available at:

http://localhost:8000

FastAPI's interactive documentation is available at:

http://localhost:8000/docs

### Docker Verification

The Dockerized application was verified locally.

-   "GET /health" returned HTTP 200.
-   "POST /ask" returned HTTP 200.
-   "/ask" returned a generated answer and document source metadata.
-   The application started successfully with Uvicorn inside the
    container.
-   ".dockerignore" reduced the Docker build context from approximately
    1.24 GB to approximately 2.92 KB.

## Deployment
Current Deployment Status: The application has been successfully containerized and verified locally using Docker. Cloud Run deployment is currently pending because the available Google Cloud project does not have an active billing account.

## Prompt Versions

Three prompt versions were created and tested progressively.

### Prompt V1

V1 was the initial prompt version.
It established the basic behavior of answering the user's question using the retrieved document context.
The main goal of V1 was to provide a simple baseline for comparison.

### Prompt V2

V2 improved the instructions from V1 by placing greater emphasis on:
- Answering accurately using the provided context.
- Avoiding unsupported information.
- Handling questions when the required information is not available.
- Reducing hallucinations.
- Keeping answers relevant to the user's question.

V2 was designed to provide a stronger balance between correctness, completeness, and grounded responses.

### Prompt V3

V3 further refined the response instructions with a stronger focus on:
- Directly answering the user's question.
- Keeping responses concise and relevant.
- Maintaining context-based answers.
- Avoiding unsupported claims.

### Prompt Version Comparison

The three versions were tested using the same set of 20 questions so that their performance could be compared consistently.
The detailed prompt changes are documented in:

evaluation/prompt_versions.md

## Prompt Testing

A set of 20 test questions was created to evaluate the three prompt versions.

The test questions cover different scenarios, including:
- Direct questions
- Ambiguous questions
- Questions requiring information from multiple parts of the context
- Questions for which the required information is not available
- Incorrectly assumed questions
- Out-of-scope questions

The same 20 questions were tested against all three prompt versions.
This resulted in:
20 questions × 3 prompt versions = 60 responses

The testing process was automated using:

evaluation/run_prompt_tests.py

The generated responses were recorded in:

evaluation/prompt_test_results.csv

## Final prompt selection

Each response was evaluated using five criteria:

1. Accuracy
2. Relevance
3. Completeness
4. Groundedness
5. Hallucination Control

Each criterion was scored on a scale of 1 to 5.

## Results

| Prompt Version | Overall Score |
|----------------|--------------:|
| V1             | 4.67 / 5      |
| V2             | 4.73 / 5      |
| V3             | 4.69 / 5      |

### Best Prompt

V2 achieved the highest overall score of *4.73/5*.
V2 provided the best balance between accuracy and completeness while maintaining strong groundedness and hallucination control.
V3 achieved the highest relevance score, but its completeness score was slightly lower than V2.
Therefore, *V2 was selected as the final prompt version.*


## Findings

The prompt evaluation showed that different prompt instructions can affect the quality of generated responses even when the same reference context is provided.

V2 achieved the highest overall score of **4.73/5** and was selected as the final prompt.

The evaluation also showed that prompt performance should not be judged using accuracy alone. Relevance, completeness, groundedness, and hallucination control provided additional insight into the quality of each prompt.

### Issues Observed

During development and testing, the following issues were observed:

- PDF extraction sometimes introduced formatting noise, such as broken words and spaces.
- Retrieved chunks sometimes contained more information than was necessary for a particular question.
- Different prompt versions produced differences in accuracy, relevance, and completeness.
- Consistent evaluation criteria were required to compare prompt versions fairly.
- The initial Docker build context was approximately 1.24 GB. After adding `.dockerignore`, it was reduced to approximately 2.92 KB.

### Future Improvements

The following improvements could be made in future versions:

- Improve automatic detection and removal of PDF headers, footers, and other extraction noise.
- Improve chunking, retrieval, and reranking strategies.
- Expand the test dataset with more questions and documents.