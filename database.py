import os
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from ingest import process_network_manuals

def initialize_vector_database():
    print("SYSTEM INFO: Initializing NetGuard AI Vector Database Pipeline...")
    
    # Target directory structure for local Chroma filesystem storage
    persist_directory = "./chroma_db"
    
    # Extract structural chunks from the extraction pipeline
    chunks = process_network_manuals()
    if not chunks:
        print("CRITICAL ERROR: Document extraction queue returned empty array. Aborting process.")
        return None

    # Performance Optimization: Filter out any metadata elements with null or empty content lengths
    validated_chunks = [doc for doc in chunks if doc.page_content and len(doc.page_content.strip()) > 0]
    print(f"SYSTEM INFO: Validation complete. Clean records: {len(validated_chunks)} of {len(chunks)} units.")

    print("SYSTEM INFO: Initializing local HuggingFace Embedding Engine...")
    # BGE-small-en-v1.5 is a production-grade, fast, highly accurate local vector model
    # CPU optimization flag passed via encode_kwarg parameter maps
    embeddings_model = HuggingFaceEmbeddings(
        model_name="BAAI/bge-small-en-v1.5",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )

    print("SYSTEM INFO: Computing vector embeddings locally and writing to ChromaDB store...")
    # Passing the validated array directly into Chroma storage allocation
    vector_db = Chroma.from_documents(
        documents=validated_chunks,
        embedding=embeddings_model,
        persist_directory=persist_directory
    )
    
    print(f"SYSTEM INFO: Vector persistence execution successful. Index saved to '{persist_directory}'.")
    return vector_db

if __name__ == "__main__":
    initialize_vector_database()