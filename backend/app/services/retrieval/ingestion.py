
from pathlib import Path

from app.services.retrieval.vector_store import get_code_collection


SUPPORTED_EXTENSIONS = {
    ".py", ".js", ".jsx", ".ts", ".tsx",
    ".java", ".cpp", ".c", ".h", ".hpp",
    ".go", ".rs", ".php",
    ".html", ".css", ".json",
    ".yaml", ".yml", ".toml",
    ".md", ".txt", ".sql"
}

IGNORED_DIRS = {
    ".git",
    ".venv",
    "venv",
    "node_modules",
    "__pycache__",
    "dist",
    "build",
    "chroma_db"
}

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200


def read_project_files(project_path: str):

    root = Path(project_path).resolve()

    if not root.is_dir():
        raise ValueError("Project directory does not exist")

    for file_path in root.rglob("*"):

        if not file_path.is_file():
            continue

        if any(part in IGNORED_DIRS for part in file_path.parts):
            continue

        if file_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        if file_path.name == ".env":
            continue

        try:
            content = file_path.read_text(
                encoding="utf-8"
            )

            if content.strip():
                yield file_path, content

        except (UnicodeDecodeError, OSError):
            continue


def split_into_chunks(content: str):

    chunks = []
    start = 0

    while start < len(content):

        end = start + CHUNK_SIZE

        chunk = content[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks


def ingest_project(project_path: str):

    collection = get_code_collection()

    documents = []
    metadatas = []
    ids = []

    root = Path(project_path).resolve()

    for file_path, content in read_project_files(project_path):

        chunks = split_into_chunks(content)

        relative_path = str(file_path.relative_to(root))

        for index, chunk in enumerate(chunks):

            documents.append(chunk)

            metadatas.append({
                "file_path": relative_path,
                "chunk_index": index,
                "extension": file_path.suffix.lower()
            })

            ids.append(
                f"{relative_path}::{index}"
            )

    if not documents:
        return 0

    collection.upsert(
        ids=ids,
        documents=documents,
        metadatas=metadatas
    )

    return len(documents)
