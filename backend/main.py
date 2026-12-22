
from pathlib import Path

import pandas as pd
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from ai.ml_engine import analyze_research_observations
from ai.rag_engine import retrieve_documents
from ai.llm_engine import generate_research_summary
from ai.supervised_ml_engine import run_supervised_analysis
from ai.attention_engine import (
    scaled_dot_product_attention,
    generate_attention_heatmap
)
from ai.chroma_rag_engine import (
    build_index,
    search_documents,
    run_retrieval_tests
)
from ai.structured_report_engine import generate_report
from ai.combined_dashboard import create_dashboard


app = FastAPI(
    title="mRNA Vaccine Clinical Intelligence Platform",
    description="Clinical research and vaccine safety intelligence API",
    version="1.1.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "synthetic_patients.csv"
DOSAGE_FILE = BASE_DIR / "data" / "dosage_references.csv"


# Request model for AI research questions
class ResearchQuestion(BaseModel):
    question: str


# Load synthetic patient data
def load_patient_data():
    if not DATA_FILE.exists():
        raise HTTPException(
            status_code=404,
            detail="Synthetic patient dataset not found."
        )

    try:
        return pd.read_csv(DATA_FILE).fillna("")
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to read patient dataset."
        )


# Load dosage reference data
def load_dosage_data():
    if not DOSAGE_FILE.exists():
        raise HTTPException(
            status_code=404,
            detail="Dosage reference dataset not found."
        )

    try:
        return pd.read_csv(DOSAGE_FILE).fillna("")
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to read dosage reference dataset."
        )


# Home API
@app.get("/")
def home():
    return {
        "project": "mRNA Vaccine Clinical Intelligence Platform",
        "message": "Welcome to the Clinical Intelligence API",
        "status": "Running successfully"
    }


# Health API
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Backend is working correctly"
    }


# Dashboard API
@app.get("/api/dashboard")
def dashboard():
    return {
        "platform": "Clinical Intelligence",
        "modules": [
            "Patient Data Analysis",
            "Biomarker Analysis",
            "Medical History Analysis",
            "Vaccine Dosage References",
            "AI Safety Intelligence"
        ],
        "status": "Ready for development"
    }


# Patient Data API
@app.get("/api/patients")
def get_patients():
    df = load_patient_data()

    return {
        "total_records": len(df),
        "patients": df.to_dict(orient="records")
    }


# Biomarker Analysis API
@app.get("/api/biomarkers")
def get_biomarker_analysis():
    df = load_patient_data()

    if "biomarker_category" not in df.columns:
        raise HTTPException(
            status_code=400,
            detail="Biomarker category column is missing."
        )

    counts = (
        df["biomarker_category"]
        .replace("", pd.NA)
        .dropna()
        .value_counts()
    )

    total = int(counts.sum())
    results = []

    for category, count in counts.items():
        percentage = (
            round((int(count) / total) * 100, 2)
            if total > 0 else 0
        )

        results.append({
            "category": str(category),
            "count": int(count),
            "percentage": percentage
        })

    return {
        "total_records": len(df),
        "records_with_biomarker": total,
        "category_count": len(results),
        "biomarker_analysis": results,
        "note": "Descriptive analysis of fictional category labels only."
    }


# Medical History API
@app.get("/api/medical-history")
def get_medical_history():
    df = load_patient_data()

    if "medical_history" not in df.columns:
        raise HTTPException(
            status_code=400,
            detail="Medical history column is missing."
        )

    history = (
        df["medical_history"]
        .astype(str)
        .str.strip()
    )

    has_history = history.ne("") & history.str.lower().ne("none")

    records_with_history = int(has_history.sum())
    records_without_history = int((~has_history).sum())

    conditions = history[has_history].value_counts()
    condition_results = []

    for condition, count in conditions.items():
        condition_results.append({
            "condition": str(condition),
            "count": int(count),
            "percentage_of_all_records": round(
                (int(count) / len(df)) * 100, 2
            ) if len(df) > 0 else 0
        })

    return {
        "total_records": len(df),
        "records_with_history": records_with_history,
        "records_without_history": records_without_history,
        "condition_count": len(condition_results),
        "medical_history_analysis": condition_results,
        "note": (
            "Descriptive analysis of fictional records. "
            "Recorded conditions do not establish clinical risk."
        )
    }


# Dosage Reference API
@app.get("/api/dosage-references")
def get_dosage_references():
    df = load_dosage_data()

    return {
        "total_references": len(df),
        "references": df.to_dict(orient="records"),
        "note": (
            "These are starter links to regulator websites, not verified "
            "product-specific dosage documents. Check the current official "
            "document, product, population, jurisdiction, version, and date. "
            "This platform does not recommend or calculate vaccine doses."
        )
    }


# Machine Learning API
@app.get("/api/ml-analysis")
def get_ml_analysis():
    result = analyze_research_observations()

    if result.get("status") == "error":
        raise HTTPException(
            status_code=500,
            detail=result.get("message")
        )

    return result


# RAG Document Search API
@app.get("/api/rag-search")
def rag_search(question: str):
    result = retrieve_documents(question)

    if result.get("status") == "error":
        raise HTTPException(
            status_code=400,
            detail=result.get("message")
        )

    return result


# NEW: RAG + Ollama Gemma AI API
@app.post("/api/rag-answer")
def rag_answer(request: ResearchQuestion):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Please enter a research question."
        )

    # Step 1: Retrieve relevant research documents
    result = retrieve_documents(question)

    if result.get("status") == "error":
        raise HTTPException(
            status_code=400,
            detail=result.get("message")
        )

    # Step 2: Get retrieved passages
    passages = result.get("results", [])

    if not passages:
        return {
            "status": "error",
            "message": "No relevant research documents found."
        }

    # Step 3: Generate summary using local Gemma model
    ai_result = generate_research_summary(
        question,
        passages
    )

    return ai_result

# --------------------------------------------------
# NEW EDUCATIONAL AI MODULE ENDPOINTS
# --------------------------------------------------

from fastapi.responses import FileResponse


# Supervised ML Analysis
@app.get("/api/supervised-ml")
def supervised_ml_analysis():
    result = run_supervised_analysis()

    if result.get("status") == "error":
        raise HTTPException(status_code=500, detail=result.get("message"))

    return result


# Self-Attention Analysis
@app.get("/api/attention")
def attention_analysis():
    return generate_attention_heatmap()


# Build Persistent ChromaDB Index
@app.post("/api/chroma-index")
def chroma_index():
    result = build_index()

    if result.get("status") == "error":
        raise HTTPException(status_code=500, detail=result.get("message"))

    return result


# Search ChromaDB Documents
@app.get("/api/chroma-search")
def chroma_search(question: str):
    result = search_documents(question)

    if result.get("status") == "error":
        raise HTTPException(status_code=400, detail=result.get("message"))

    return result


# Run Five RAG Retrieval Tests
@app.get("/api/chroma-tests")
def chroma_tests():
    return {
        "status": "success",
        "tests": run_retrieval_tests()
    }


# Generate Pydantic-Validated Reports
@app.post("/api/structured-report")
def structured_report():
    generate_report()

    report_dir = BASE_DIR / "reports"

    return {
        "status": "success",
        "json_report": str(
            (report_dir / "structured_research_report.json").relative_to(BASE_DIR)
        ),
        "markdown_report": str(
            (report_dir / "structured_research_report.md").relative_to(BASE_DIR)
        ),
        "message": "Pydantic-validated reports generated."
    }


# Generate Combined Dashboard
@app.post("/api/combined-dashboard")
def generate_combined_dashboard():
    try:
        create_dashboard()
        return {
            "status": "success",
            "image": "reports/combined_dashboard.png"
        }
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


# Display Combined Dashboard Image
@app.get("/api/combined-dashboard/image")
def combined_dashboard_image():
    image_path = BASE_DIR / "reports" / "combined_dashboard.png"

    if not image_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Combined dashboard image not found."
        )

    return FileResponse(
        image_path,
        media_type="image/png",
        filename="combined_dashboard.png"
    )

