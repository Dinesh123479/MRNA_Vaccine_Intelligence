
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


BASE_DIR = Path(__file__).resolve().parents[2]
DOCUMENTS_DIR = BASE_DIR / "documents"


def load_documents():
    """
    Read text documents from the documents folder.
    Only .txt files are supported in this first version.
    """

    DOCUMENTS_DIR.mkdir(parents=True, exist_ok=True)

    documents = []

    for file_path in DOCUMENTS_DIR.glob("*.txt"):
        try:
            content = file_path.read_text(
                encoding="utf-8"
            ).strip()

            if content:
                documents.append({
                    "source": file_path.name,
                    "content": content
                })

        except (OSError, UnicodeError):
            continue

    return documents


def split_into_chunks(text, chunk_size=700):
    """
    Split document text into smaller passages.
    """

    words = text.split()
    chunks = []

    for start in range(0, len(words), chunk_size):
        chunk = " ".join(
            words[start:start + chunk_size]
        )

        if chunk.strip():
            chunks.append(chunk)

    return chunks


def retrieve_documents(question, top_k=3):
    """
    Find text passages most similar to a research question.

    Uses TF-IDF and cosine similarity.
    This is document retrieval, not medical interpretation.
    """

    if not question or not question.strip():
        return {
            "status": "error",
            "message": "Please enter a research question."
        }

    documents = load_documents()

    if not documents:
        return {
            "status": "no_documents",
            "message": "No text documents found.",
            "instructions": (
                "Add trusted research documents as .txt files "
                "inside the documents folder."
            ),
            "results": []
        }

    passages = []

    for document in documents:
        chunks = split_into_chunks(document["content"])

        for chunk_number, chunk in enumerate(chunks, start=1):
            passages.append({
                "source": document["source"],
                "chunk": chunk_number,
                "text": chunk
            })

    if not passages:
        return {
            "status": "no_content",
            "message": "The available documents contain no readable text.",
            "results": []
        }

    texts = [passage["text"] for passage in passages]

    try:
        vectorizer = TfidfVectorizer(
            stop_words="english"
        )

        document_vectors = vectorizer.fit_transform(texts)

        question_vector = vectorizer.transform([question])

        scores = cosine_similarity(
            question_vector,
            document_vectors
        ).flatten()

        ranked_indices = scores.argsort()[::-1][:top_k]

        results = []

        for index in ranked_indices:
            score = float(scores[index])

            if score <= 0:
                continue

            results.append({
                "source": passages[index]["source"],
                "chunk": passages[index]["chunk"],
                "similarity_score": round(score, 4),
                "text": passages[index]["text"]
            })

        return {
            "status": "success",
            "retrieval_method": "TF-IDF + Cosine Similarity",
            "question": question,
            "documents_searched": len(documents),
            "passages_retrieved": len(results),
            "results": results,
            "limitation": (
                "Similarity scores measure textual relevance, "
                "not medical accuracy or clinical importance. "
                "Retrieved passages require source verification."
            )
        }

    except ValueError:
        return {
            "status": "insufficient_text",
            "message": (
                "The documents do not contain enough searchable "
                "text to perform retrieval."
            ),
            "results": []
        }
