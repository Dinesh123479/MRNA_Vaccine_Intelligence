
from pathlib import Path
import json

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report
)
import joblib


BASE_DIR = Path(__file__).resolve().parents[2]
DATA_FILE = BASE_DIR / "data" / "patient_records.csv"
MODEL_DIR = BASE_DIR / "models"

TARGET = "Reaction_Score"

FEATURES = [
    "Age",
    "Biomarker_Level",
    "Pre_Existing_Conditions",
    "Vaccine_Dose_mcg",
    "Prior_Reaction_History"
]


def run_supervised_analysis():

    if not DATA_FILE.exists():
        return {
            "status": "error",
            "message": "patient_records.csv not found."
        }

    try:
        # Preserve the literal category "None" in reaction history.
        df = pd.read_csv(
            DATA_FILE,
            keep_default_na=False
        )

        required = FEATURES + [TARGET]
        missing_columns = [
            col for col in required if col not in df.columns
        ]

        if missing_columns:
            return {
                "status": "error",
                "message": f"Missing columns: {missing_columns}"
            }

        # Convert numeric columns safely.
        numeric_columns = [
            "Age",
            "Biomarker_Level",
            "Vaccine_Dose_mcg"
        ]

        for column in numeric_columns + [TARGET]:
            df[column] = pd.to_numeric(
                df[column].replace("", pd.NA),
                errors="coerce"
            )

        # Keep rows with a valid target label.
        df = df.dropna(subset=[TARGET]).copy()

        if df.empty or df[TARGET].nunique() != 2:
            return {
                "status": "error",
                "message": "Two valid target classes are required."
            }

        if not set(df[TARGET].unique()).issubset({0, 1}):
            return {
                "status": "error",
                "message": "Reaction_Score must contain only 0 and 1."
            }

        X = df[FEATURES].copy()
        y = df[TARGET].astype(int)

        numeric_features = [
            "Age",
            "Biomarker_Level",
            "Vaccine_Dose_mcg"
        ]

        categorical_features = [
            "Pre_Existing_Conditions",
            "Prior_Reaction_History"
        ]

        numeric_pipeline = Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler())
        ])

        categorical_pipeline = Pipeline([
            ("imputer", SimpleImputer(
                strategy="constant",
                fill_value="Unknown"
            )),
            ("encoder", OneHotEncoder(
                handle_unknown="ignore"
            ))
        ])

        preprocessor = ColumnTransformer([
            ("numeric", numeric_pipeline, numeric_features),
            ("categorical", categorical_pipeline, categorical_features)
        ])

        models = {
            "Logistic Regression": LogisticRegression(
                max_iter=1000,
                random_state=42
            ),
            "Random Forest": RandomForestClassifier(
                n_estimators=150,
                random_state=42,
                class_weight="balanced"
            )
        }

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.20,
            random_state=42,
            stratify=y
        )

        results = {}
        trained_models = {}

        for name, classifier in models.items():

            pipeline = Pipeline([
                ("preprocessor", preprocessor),
                ("classifier", classifier)
            ])

            pipeline.fit(X_train, y_train)

            predictions = pipeline.predict(X_test)
            probabilities = pipeline.predict_proba(X_test)[:, 1]

            results[name] = {
                "accuracy": round(
                    accuracy_score(y_test, predictions), 4
                ),
                "precision": round(
                    precision_score(
                        y_test, predictions, zero_division=0
                    ), 4
                ),
                "recall": round(
                    recall_score(
                        y_test, predictions, zero_division=0
                    ), 4
                ),
                "f1_score": round(
                    f1_score(
                        y_test, predictions, zero_division=0
                    ), 4
                ),
                "roc_auc": round(
                    roc_auc_score(y_test, probabilities), 4
                ),
                "confusion_matrix": confusion_matrix(
                    y_test, predictions
                ).tolist(),
                "classification_report": classification_report(
                    y_test,
                    predictions,
                    zero_division=0,
                    output_dict=True
                )
            }

            trained_models[name] = pipeline

        # Select the model with the highest test ROC-AUC.
        best_name = max(
            results,
            key=lambda name: results[name]["roc_auc"]
        )

        MODEL_DIR.mkdir(parents=True, exist_ok=True)

        model_path = MODEL_DIR / "educational_classifier.joblib"
        joblib.dump(trained_models[best_name], model_path)

        output = {
            "status": "success",
            "dataset": "patient_records.csv",
            "total_records": int(len(df)),
            "training_records": int(len(X_train)),
            "testing_records": int(len(X_test)),
            "target": TARGET,
            "target_note": (
                "Reaction_Score is treated only as a supplied "
                "educational dataset label."
            ),
            "models": results,
            "selected_model": best_name,
            "saved_model": str(model_path.relative_to(BASE_DIR)),
            "limitations": (
                "This educational model does not estimate clinical "
                "risk, determine vaccine safety, or recommend doses. "
                "Metrics describe this dataset split only."
            )
        }

        return output

    except Exception as error:
        return {
            "status": "error",
            "message": str(error)
        }


if __name__ == "__main__":
    result = run_supervised_analysis()
    print(json.dumps(result, indent=4, default=str))
