
import hashlib

from app.services.retrieval.vector_store import get_code_collection
from app.services.retrieval.ingestion import resolve_project_path


def search_project(
    query: str,
    project_path: str,
    top_k: int = 5
):

    root = resolve_project_path(project_path)

    project_id = hashlib.sha256(
        str(root).encode("utf-8")
    ).hexdigest()[:16]

    collection = get_code_collection()

    total_chunks = collection.count()

    if total_chunks == 0:
        return []

    results = collection.query(
        query_texts=[query],
        n_results=min(top_k, total_chunks),
        where={"project_id": project_id},
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    retrieved_chunks = []

    for document, metadata, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ):

        retrieved_chunks.append({
            "content": document,
            "file_path": metadata["file_path"],
            "chunk_index": metadata["chunk_index"],
            "distance": distance
        })

    return retrieved_chunks
