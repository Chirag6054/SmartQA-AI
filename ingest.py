import os
from langchain_community.document_loaders import DirectoryLoader, TextLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

def process_network_manuals():
    print("SYSTEM INFO: Starting NetGuard AI Ingestion Engine...")
    
    data_dir = "./data"
    
    if not os.path.exists(data_dir) or not os.listdir(data_dir):
        print(f"CRITICAL ERROR: The '{data_dir}' folder is missing or empty! Drop some files there first.")
        return None

    print("SYSTEM INFO: Loading raw technical documentation from /data...")
    
    # Explicitly map file extensions to their respective processing classes
    # This prevents the loader from processing binary PDFs as standard text streams
    loaders = {
        ".txt": TextLoader,
        ".pdf": PyPDFLoader
    }
    
    raw_documents = []
    
    # Iterate through target directory to process individual file formats cleanly
    for extension, loader_class in loaders.items():
        loader = DirectoryLoader(
            data_dir,
            glob=f"**/*{extension}",
            loader_cls=loader_class,
            silent_errors=False,
            use_multithreading=True
        )
        # Append extracted document segments into the memory pool
        raw_documents.extend(loader.load())
        
    print(f"SYSTEM INFO: Successfully loaded {len(raw_documents)} raw document file(s).")

    print("SYSTEM INFO: Slicing text into optimized chunks...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    
    final_chunks = text_splitter.split_documents(raw_documents)
    print(f"SYSTEM INFO: Slicing Complete! Created {len(final_chunks)} individual data chunks.")
    
    if final_chunks:
        print("\n--- DEBUG INTERFACE: SAMPLE CHUNK PREVIEW ---")
        print(final_chunks[0].page_content[:500])
        print("---------------------------------------------\n")
        
    return final_chunks

if __name__ == "__main__":
    process_network_manuals()