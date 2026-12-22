
from pathlib import Path

import pandas as pd
from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import TfidfVectorizer


BASE_DIR = Path(__file__).resolve().parents[2]

DATA_FILE = BASE_DIR / "data" / "synthetic_patients.csv"


def analyze_research_observations():
    """
    Exploratory grouping of fictional research observations.

    This analysis does not estimate clinical risk,
    predict adverse events, or establish causation.
    """

    if not DATA_FILE.exists():
        return {
            "status": "error",
            "message": "Synthetic dataset not found."
        }

    try:
        df = pd.read_csv(DATA_FILE).fillna("")

        if "research_observation" not in df.columns:
            return {
                "status": "error",
                "message": "Research observation column is missing."
            }

        observations = (
            df["research_observation"]
            .astype(str)
            .str.strip()
        )

        valid_observations = observations[
            observations != ""
        ]

        if len(valid_observations) < 3:
            return {
                "status": "insufficient_data",
                "message": "At least 3 observations are required.",
                "total_observations": len(valid_observations)
            }

        vectorizer = TfidfVectorizer(
            stop_words="english",
            max_features=100
        )

        feature_matrix = vectorizer.fit_transform(
            valid_observations
        )

        if feature_matrix.shape[1] < 2:
            return {
                "status": "insufficient_text",
                "message": "Not enough distinct terms for grouping."
            }

        cluster_count = min(2, len(valid_observations))

        model = KMeans(
            n_clusters=cluster_count,
            random_state=42,
            n_init=10
        )

        labels = model.fit_predict(feature_matrix)

        results = []

        for cluster_id in sorted(set(labels)):
            cluster_size = int(
                (labels == cluster_id).sum()
            )

            results.append({
                "group": int(cluster_id) + 1,
                "observation_count": cluster_size
            })

        return {
            "status": "success",
            "analysis_type": "Exploratory text clustering",
            "algorithm": "TF-IDF + K-Means",
            "total_observations": len(valid_observations),
            "number_of_groups": len(results),
            "groups": results,
            "limitation": (
                "Groups reflect text similarity in a small fictional "
                "dataset. They are not clinical risk categories, "
                "medical predictions, or evidence of causation."
            )
        }

    except Exception as error:
        return {
            "status": "error",
            "message": str(error)
        }
