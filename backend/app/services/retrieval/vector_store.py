
from pathlib import Path

import chromadb
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction


# Find backend directory
BACKEND_DIR = Path(__file__).resolve().parents[3]

# Persistent database directory
CHROMA_DIR = BACKEND_DIR / "chroma_db"

CHROMA_DIR.mkdir(parents=True, exist_ok=True)


# Create persistent ChromaDB client
chroma_client = chromadb.PersistentClient(
    path=str(CHROMA_DIR)
)


# Local ONNX embedding function
embedding_function = DefaultEmbeddingFunction()


# Create or access ForgeServe collection
code_collection = chroma_client.get_or_create_collection(
    name="forgeserve_codebase",
    embedding_function=embedding_function,
    metadata={"hnsw:space": "cosine"}
)


# Return collection for other modules
def get_code_collection():
    return code_collection
