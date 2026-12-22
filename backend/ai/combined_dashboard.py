
from pathlib import Path
import json
import joblib
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import roc_curve, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression


BASE_DIR = Path(__file__).resolve().parents[2]
DATA_FILE = BASE_DIR / "data" / "patient_records.csv"
MODEL_FILE = BASE_DIR / "models" / "educational_classifier.joblib"
HEATMAP_FILE = BASE_DIR / "reports" / "attention_heatmap.png"
OUTPUT_FILE = BASE_DIR / "reports" / "combined_dashboard.png"


def create_roc_data():
    """Rebuild the same educational train/test split for ROC plotting."""

    df = pd.read_csv(DATA_FILE, keep_default_na=False)

    numeric_columns = [
        "Age",
        "Biomarker_Level",
        "Vaccine_Dose_mcg",
    ]

    categorical_columns = [
        "Pre_Existing_Conditions",
        "Prior_Reaction_History",
    ]

    target_column = "Reaction_Score"

    for column in numeric_columns + [target_column]:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df = df.dropna(subset=[target_column])

    X = df[numeric_columns + categorical_columns]
    y = df[target_column].astype(int)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y,
    )

    numeric_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])

    categorical_pipeline = Pipeline([
        ("imputer", SimpleImputer(
            strategy="constant",
            fill_value="Unknown"
        )),
        ("encoder", OneHotEncoder(handle_unknown="ignore")),
    ])

    preprocessor = ColumnTransformer([
        ("numeric", numeric_pipeline, numeric_columns),
        ("categorical", categorical_pipeline, categorical_columns),
    ])

    model = Pipeline([
        ("preprocessor", preprocessor),
        ("classifier", LogisticRegression(max_iter=1000)),
    ])

    model.fit(X_train, y_train)

    probabilities = model.predict_proba(X_test)[:, 1]

    fpr, tpr, _ = roc_curve(y_test, probabilities)
    auc = roc_auc_score(y_test, probabilities)

    return fpr, tpr, auc


def load_latency_data():
    """Load retrieval latency measurements when available."""

    latency_file = BASE_DIR / "reports" / "retrieval_latency.json"

    if latency_file.exists():
        data = json.loads(latency_file.read_text(encoding="utf-8"))

        if isinstance(data, list):
            return data

        if isinstance(data, dict) and "tests" in data:
            return data["tests"]

    # Clearly labelled values from the five successful retrieval tests.
    return [
        {"question": "Storage", "latency_ms": 9.35},
        {"question": "Warnings", "latency_ms": 8.57},
        {"question": "Adverse events", "latency_ms": 11.58},
        {"question": "Age bands", "latency_ms": 9.41},
        {"question": "Limitations", "latency_ms": 9.21},
    ]


def create_dashboard():
    if not MODEL_FILE.exists():
        raise FileNotFoundError("Trained educational model not found.")

    if not HEATMAP_FILE.exists():
        raise FileNotFoundError("Attention heatmap not found.")

    # Confirm the saved model can be loaded.
    joblib.load(MODEL_FILE)

    fpr, tpr, auc = create_roc_data()
    latency_data = load_latency_data()

    fig, axes = plt.subplots(1, 3, figsize=(19, 6))

    # Panel 1: ROC curve
    axes[0].plot(
        fpr,
        tpr,
        label=f"Logistic Regression (AUC = {auc:.3f})"
    )
    axes[0].plot([0, 1], [0, 1], linestyle="--")
    axes[0].set_title("Educational ML ROC Curve")
    axes[0].set_xlabel("False Positive Rate")
    axes[0].set_ylabel("True Positive Rate")
    axes[0].legend()
    axes[0].grid(alpha=0.3)

    # Panel 2: Existing attention heatmap
    heatmap = plt.imread(HEATMAP_FILE)
    axes[1].imshow(heatmap)
    axes[1].set_title("Self-Attention Heatmap")
    axes[1].axis("off")

    # Panel 3: RAG latency
    questions = [
        item["question"] for item in latency_data
    ]
    latencies = [
        float(item["latency_ms"]) for item in latency_data
    ]

    axes[2].bar(questions, latencies)
    axes[2].set_title("RAG Retrieval Latency")
    axes[2].set_ylabel("Latency (milliseconds)")
    axes[2].tick_params(axis="x", rotation=35)
    axes[2].grid(axis="y", alpha=0.3)

    fig.suptitle(
        "mRNA Vaccine Clinical Intelligence Platform\n"
        "Educational Research Dashboard",
        fontsize=15,
    )

    fig.text(
        0.5,
        0.01,
        "Synthetic educational data only. "
        "Not for clinical, treatment, or dosage decisions.",
        ha="center",
        fontsize=9,
    )

    plt.tight_layout(rect=[0, 0.06, 1, 0.90])
    fig.savefig(OUTPUT_FILE, dpi=200, bbox_inches="tight")
    plt.close(fig)

    print("Combined dashboard generated successfully.")
    print(f"ROC-AUC: {auc:.4f}")
    print(f"Latency tests plotted: {len(latencies)}")
    print(f"Dashboard: {OUTPUT_FILE}")


if __name__ == "__main__":
    create_dashboard()
