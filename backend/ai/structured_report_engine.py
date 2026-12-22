
from pathlib import Path
import json

from pydantic import BaseModel, Field


BASE_DIR = Path(__file__).resolve().parents[2]
REPORTS_DIR = BASE_DIR / "reports"
REPORTS_DIR.mkdir(exist_ok=True)


class ModelMetrics(BaseModel):
    model_name: str
    accuracy: float = Field(ge=0, le=1)
    precision: float = Field(ge=0, le=1)
    recall: float = Field(ge=0, le=1)
    f1_score: float = Field(ge=0, le=1)
    roc_auc: float = Field(ge=0, le=1)


class RetrievalSummary(BaseModel):
    documents_processed: int = Field(ge=0)
    chunks_created: int = Field(ge=0)
    retrieval_tests: int = Field(ge=0)
    average_latency_ms: float = Field(ge=0)


class ResearchReport(BaseModel):
    project_name: str
    report_type: str
    dataset_records: int = Field(ge=0)
    selected_model: ModelMetrics
    retrieval: RetrievalSummary
    key_findings: list[str]
    limitations: list[str]
    educational_disclaimer: str


def generate_report():
    """Generate Pydantic-validated educational research reports."""

    report = ResearchReport(
        project_name="mRNA Vaccine Clinical Intelligence Platform",
        report_type="Educational Research Analysis",
        dataset_records=500,
        selected_model=ModelMetrics(
            model_name="Logistic Regression",
            accuracy=0.73,
            precision=0.7391,
            recall=0.6939,
            f1_score=0.7158,
            roc_auc=0.7731,
        ),
        retrieval=RetrievalSummary(
            documents_processed=2,
            chunks_created=4,
            retrieval_tests=5,
            average_latency_ms=9.624,
        ),
        key_findings=[
            "The educational Logistic Regression model achieved "
            "a test ROC-AUC of 0.7731.",
            "Five semantic retrieval tests completed successfully.",
            "The illustrative self-attention module generated "
            "an attention heatmap.",
        ],
        limitations=[
            "The dataset is synthetic educational data.",
            "Classification metrics do not establish clinical safety.",
            "Retrieved documents have not been independently "
            "verified as clinical or regulatory guidance.",
            "The attention example uses illustrative numerical data.",
            "Model outputs must not be used for diagnosis, treatment, "
            "vaccine selection, or dosage decisions.",
        ],
        educational_disclaimer=(
            "This project is an academic educational prototype only. "
            "It is not a medical device or clinical decision-support "
            "system. It must not be used to make medical or dosage decisions."
        ),
    )

    # Pydantic validates the report before saving.
    validated_json = report.model_dump_json(indent=4)

    json_path = REPORTS_DIR / "structured_research_report.json"
    json_path.write_text(validated_json, encoding="utf-8")

    # Generate a Markdown version from the validated report.
    markdown = f"""# {report.project_name}

## Report Type
{report.report_type}

## Dataset
Records analyzed: {report.dataset_records}

## Supervised ML Results

- Model: {report.selected_model.model_name}
- Accuracy: {report.selected_model.accuracy:.4f}
- Precision: {report.selected_model.precision:.4f}
- Recall: {report.selected_model.recall:.4f}
- F1 Score: {report.selected_model.f1_score:.4f}
- ROC-AUC: {report.selected_model.roc_auc:.4f}

## RAG Results

- Documents processed: {report.retrieval.documents_processed}
- Chunks created: {report.retrieval.chunks_created}
- Retrieval tests: {report.retrieval.retrieval_tests}
- Average latency: {report.retrieval.average_latency_ms:.3f} ms

## Key Findings

{chr(10).join("- " + item for item in report.key_findings)}

## Limitations

{chr(10).join("- " + item for item in report.limitations)}

## Educational Disclaimer

{report.educational_disclaimer}
"""

    markdown_path = REPORTS_DIR / "structured_research_report.md"
    markdown_path.write_text(markdown, encoding="utf-8")

    print("Structured report generated successfully.")
    print(f"JSON report: {json_path}")
    print(f"Markdown report: {markdown_path}")
    print("Pydantic validation: PASSED")


if __name__ == "__main__":
    generate_report()
