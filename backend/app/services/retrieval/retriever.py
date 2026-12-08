
from app.services.retrieval.vector_store import get_code_collection


def search_project(query: str, top_k: int = 5):

    collection = get_code_collection()

    total_chunks = collection.count()

    if total_chunks == 0:
        return []

    results = collection.query(
        query_texts=[query],
        n_results=min(top_k, total_chunks),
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
