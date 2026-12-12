
import os
import hashlib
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


def resolve_project_path(project_path: str) -> Path:

    workspace = Path(
        os.getenv("FORGESERVE_WORKSPACE", "/workspace")
    ).resolve()

    root = Path(project_path).resolve()

    if not workspace.is_dir():
        raise ValueError("Workspace directory does not exist")

    try:
        relative_path = root.relative_to(workspace)
    except ValueError:
        raise ValueError(
            "Project must be inside the allowed workspace"
        )

    if relative_path == Path("."):
        raise ValueError(
            "Please provide a project folder inside the workspace"
        )

    if not root.is_dir():
        raise ValueError("Project directory does not exist")

    return root


def read_project_files(project_path: str):

    root = resolve_project_path(project_path)

    for file_path in root.rglob("*"):

        if not file_path.is_file():
            continue

        try:
            resolved_file = file_path.resolve()
            resolved_file.relative_to(root)
        except (ValueError, OSError):
            continue

        relative_path = file_path.relative_to(root)

        if any(part in IGNORED_DIRS for part in relative_path.parts):
            continue

        if file_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        if file_path.name.startswith(".env"):
            continue

        try:
            content = file_path.read_text(encoding="utf-8")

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

    root = resolve_project_path(project_path)

    collection = get_code_collection()

    project_id = hashlib.sha256(
        str(root).encode("utf-8")
    ).hexdigest()[:16]

    documents = []
    metadatas = []
    ids = []

    for file_path, content in read_project_files(str(root)):

        chunks = split_into_chunks(content)

        relative_path = str(file_path.relative_to(root))

        for index, chunk in enumerate(chunks):

            documents.append(chunk)

            metadatas.append({
                "project_id": project_id,
                "file_path": relative_path,
                "chunk_index": index,
                "extension": file_path.suffix.lower()
            })

            ids.append(
                f"{project_id}::{relative_path}::{index}"
            )

    # Remove previously indexed chunks of this project.
    # This also handles deleted and shortened files.
    collection.delete(
        where={"project_id": project_id}
    )

    if not documents:
        return 0

    collection.upsert(
        ids=ids,
        documents=documents,
        metadatas=metadatas
    )

    return len(documents)
