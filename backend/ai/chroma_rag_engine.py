
from pathlib import Path
import json
import time

import chromadb
from docx import Document
from sentence_transformers import SentenceTransformer


BASE_DIR = Path(__file__).resolve().parents[2]
DOCUMENT_DIR = BASE_DIR / "documents"
DB_DIR = BASE_DIR / "chroma_db"

COLLECTION_NAME = "educational_vaccine_documents"
MODEL_NAME = "all-MiniLM-L6-v2"

_model = None


def get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)
    return _model


def extract_text(file_path):
    if file_path.suffix.lower() == ".txt":
        return file_path.read_text(
            encoding="utf-8",
            errors="replace"
        )

    if file_path.suffix.lower() == ".docx":
        document = Document(file_path)
        paragraphs = [
            paragraph.text.strip()
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        ]
        return "\n".join(paragraphs)

    return ""


def chunk_text(text, chunk_words=400, overlap_words=50):
    words = text.split()
    chunks = []

    start = 0
    while start < len(words):
        end = min(start + chunk_words, len(words))
        chunk = " ".join(words[start:end])

        if chunk.strip():
            chunks.append(chunk)

        if end == len(words):
            break

        start = end - overlap_words

    return chunks


def get_collection():
    client = chromadb.PersistentClient(path=str(DB_DIR))

    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"description": "Educational project documents"}
    )


def build_index():
    collection = get_collection()
    model = get_model()

    files = list(DOCUMENT_DIR.glob("*.txt"))
    files += list(DOCUMENT_DIR.glob("*.docx"))

    if not files:
        return {
            "status": "error",
            "message": "No supported documents found."
        }

    documents = []
    ids = []
    metadatas = []

    for file_path in files:
        text = extract_text(file_path)

        if not text.strip():
            continue

        chunks = chunk_text(text)

        for index, chunk in enumerate(chunks):
            documents.append(chunk)
            ids.append(f"{file_path.stem}_{index}")
            metadatas.append({
                "source": file_path.name,
                "chunk": index
            })

    if not documents:
        return {
            "status": "error",
            "message": "No readable text found."
        }

    # Generate embeddings.
    embeddings = model.encode(
        documents,
        normalize_embeddings=True
    ).tolist()

    # Replace old entries to avoid duplicates.
    collection.delete(
        where={"source": {"$in": [f.name for f in files]}}
    ) if collection.count() else None

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return {
        "status": "success",
        "documents_processed": len(files),
        "chunks_created": len(documents),
        "collection_count": collection.count(),
        "database_path": str(DB_DIR)
    }


def search_documents(question, top_k=3):
    collection = get_collection()
    model = get_model()

    if collection.count() == 0:
        return {
            "status": "error",
            "message": "Build the document index first."
        }

    start_time = time.perf_counter()

    query_embedding = model.encode(
        [question],
        normalize_embeddings=True
    ).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=min(top_k, collection.count())
    )

    latency_ms = round(
        (time.perf_counter() - start_time) * 1000,
        2
    )

    passages = []

    for index, document in enumerate(results["documents"][0]):
        passages.append({
            "text": document,
            "source": results["metadatas"][0][index]["source"],
            "distance": round(
                results["distances"][0][index], 4
            )
        })

    return {
        "status": "success",
        "question": question,
        "retrieved_passages": passages,
        "latency_ms": latency_ms,
        "note": (
            "Similarity retrieves text; it does not verify "
            "medical accuracy or establish clinical evidence."
        )
    }


def run_retrieval_tests():
    questions = [
        "What does the educational document say about storage?",
        "What general warnings are mentioned?",
        "How are adverse events documented?",
        "What does the course material say about age bands?",
        "What are the limitations of this reference document?"
    ]

    results = []

    for question in questions:
        result = search_documents(question)

        results.append({
            "question": question,
            "status": result["status"],
            "latency_ms": result.get("latency_ms"),
            "sources": [
                passage["source"]
                for passage in result.get(
                    "retrieved_passages", []
                )
            ]
        })

    return results


if __name__ == "__main__":
    print("Building educational document index...")
    index_result = build_index()
    print(json.dumps(index_result, indent=4))

    if index_result["status"] == "success":
        print("\nRunning five retrieval tests...")
        tests = run_retrieval_tests()
        print(json.dumps(tests, indent=4))
