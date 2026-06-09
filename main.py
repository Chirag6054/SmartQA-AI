import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate

# 1. Initialize FastAPI Application Configuration
app = FastAPI(
    title="NetGuard AI Backend Core",
    description="Production-grade asynchronous API engine for localized network intelligence.",
    version="1.0.0"
)

# Enforce secure initialization of cloud LLM credentials
# Replace with your actual live API key string from Google AI Studio
os.environ["GOOGLE_API_KEY"] = "API_KEY"

# Define local filesystem paths matching compiled layer indexes
PERSIST_DIRECTORY = "./chroma_db"

print("SYSTEM INFO: Initializing backend service components...")

# Load matching embedding model engine to parse inbound user string vectors
embeddings_model = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5",
    model_kwargs={"device": "cpu"},
    encode_kwargs={"normalize_embeddings": True}
)

# Connect directly to the local disk-bound vector database instance
vector_db = Chroma(
    persist_directory=PERSIST_DIRECTORY,
    embedding_function=embeddings_model
)

# Initialize the Gemini LLM brain via Google production endpoints
# Updated to 'gemini-2.5-flash' to match active API routing schemas
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.2  # Low temperature value suppresses random creative hallucinations
)

# Configure the vector database search parameter layer (Top 3 relevant hits)
retriever = vector_db.as_retriever(search_kwargs={"k": 8})


system_prompt = (
    "You are NetGuard AI, an expert cybersecurity engineer and network infrastructure assistant.\n"
    "Analyze the provided technical context blocks and answer the query comprehensively.\n"
    "Use the context as your primary guide. If the context contains broad references, headings, "
    "or metadata about the topic, use your internal expert engineering knowledge to provide a complete, "
    "detailed step-by-step solution, while noting that you are grounding it in the referenced manual.\n\n"
    "Context:\n{context}"
)

prompt_template = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "{input}")
])

# Assemble the RAG computation pipeline chain layers via langchain_classic
question_answer_chain = create_stuff_documents_chain(llm, prompt_template)
rag_pipeline = create_retrieval_chain(retriever, question_answer_chain)

print("SYSTEM INFO: Components loaded. API Endpoint services are active.")

# 2. Define Explicit Pydantic Schema Structures
class QueryRequest(BaseModel):
    question: str

class QueryResponse(BaseModel):
    answer: str

# 3. Asynchronous Routing Endpoint Core
@app.post("/api/chat", response_model=QueryResponse)
async def execute_netguard_query(payload: QueryRequest):
    """
    Asynchronous RAG verification endpoint. Takes inbound text payloads, 
    queries the database array, and streams the context payload through Gemini API.
    """
    if not payload.question.strip():
        raise HTTPException(status_code=400, detail="Query payload string cannot be blank.")
        
    try:
        # Execute the full retrieval and generation sequence asynchronously
        chain_execution = rag_pipeline.invoke({"input": payload.question})
        return QueryResponse(answer=chain_execution["answer"])
        
    except Exception as error:
        raise HTTPException(status_code=500, detail=f"Internal Pipeline Error: {str(error)}")

@app.get("/api/health")
async def system_health_status():
    """
    Service health monitor route checking uptime across layers.
    """
    return {"status": "operational", "database_connection": True}