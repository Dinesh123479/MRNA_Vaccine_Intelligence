
import json
import urllib.request
import urllib.error


OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "gemma3:1b"


def generate_research_summary(question, passages):
    """
    Generate an educational research summary using
    information retrieved by the RAG engine.
    """

    if not passages:
        return {
            "status": "error",
            "message": "No relevant research documents were found."
        }

    evidence = ""

    for passage in passages:
        source = passage.get("source", "Unknown source")
        content = passage.get("text", "")

        evidence += (
            f"\nSource: {source}\n"
            f"Information: {content}\n"
        )

    system_prompt = """
You are an educational research summarization assistant.

Rules:
1. Use only the supplied research information.
2. Do not invent facts or references.
3. If information is insufficient, clearly say so.
4. Distinguish reported events from proven causation.
5. Never diagnose patients.
6. Never recommend personalized vaccine doses,
   vaccination schedules, or medical treatment.
7. Explain information in simple English.
8. Mention the source names when possible.
9. State that your response is educational,
   not medical advice.
"""

    user_prompt = f"""
Research question:
{question}

Retrieved research information:
{evidence}

Prepare a clear summary based only on the information above.
Mention any limitations in the available evidence.
"""

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        "stream": False
    }

    try:
        request = urllib.request.Request(
            OLLAMA_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        with urllib.request.urlopen(request, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))

        answer = result.get("message", {}).get("content", "")

        return {
            "status": "success",
            "answer": answer,
            "model": MODEL_NAME,
            "sources": list(set(
                passage.get("source", "Unknown source")
                for passage in passages
            )),
            "limitation": (
                "Educational research summary only. "
                "Not a clinical assessment or medical recommendation."
            )
        }

    except urllib.error.URLError as error:
        return {
            "status": "error",
            "message": (
                "Could not connect to Ollama. "
                "Make sure Ollama is running. "
                f"Details: {error}"
            )
        }

    except Exception as error:
        return {
            "status": "error",
            "message": str(error)
        }
