
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


BASE_DIR = Path(__file__).resolve().parents[2]
OUTPUT_DIR = BASE_DIR / "reports"
HEATMAP_FILE = OUTPUT_DIR / "attention_heatmap.png"


def scaled_dot_product_attention():
    """
    Educational self-attention demonstration.

    Q, K and V are generated from a small illustrative
    numeric sequence. They are not patient measurements.
    """

    # Illustrative input sequence (4 tokens, 3 features).
    X = np.array([
        [1.0, 0.0, 1.0],
        [0.0, 2.0, 1.0],
        [1.0, 1.0, 0.0],
        [0.0, 1.0, 2.0]
    ])

    # Deterministic projection matrices.
    Wq = np.array([
        [0.5, 0.1],
        [0.2, 0.6],
        [0.3, 0.4]
    ])

    Wk = np.array([
        [0.4, 0.2],
        [0.1, 0.5],
        [0.6, 0.3]
    ])

    Wv = np.array([
        [0.7, 0.2],
        [0.3, 0.8],
        [0.5, 0.4]
    ])

    # Query, Key and Value.
    Q = X @ Wq
    K = X @ Wk
    V = X @ Wv

    # Scaled dot-product attention.
    scores = Q @ K.T
    scores = scores / np.sqrt(K.shape[1])

    # Numerically stable softmax.
    scores = scores - np.max(scores, axis=1, keepdims=True)
    weights = np.exp(scores)
    attention_weights = weights / np.sum(
        weights, axis=1, keepdims=True
    )

    # Attention output.
    attention_output = attention_weights @ V

    return {
        "query": Q.tolist(),
        "key": K.tolist(),
        "value": V.tolist(),
        "attention_weights": attention_weights.tolist(),
        "attention_output": attention_output.tolist(),
        "explanation": (
            "Illustrative self-attention calculation using "
            "a fictional numeric sequence."
        )
    }


def generate_attention_heatmap():
    result = scaled_dot_product_attention()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(8, 6))

    sns.heatmap(
        result["attention_weights"],
        annot=True,
        fmt=".2f",
        cmap="Blues",
        xticklabels=["Token 1", "Token 2", "Token 3", "Token 4"],
        yticklabels=["Token 1", "Token 2", "Token 3", "Token 4"]
    )

    plt.title("Educational Self-Attention Heatmap")
    plt.xlabel("Key Tokens")
    plt.ylabel("Query Tokens")
    plt.tight_layout()

    plt.savefig(HEATMAP_FILE, dpi=150)
    plt.close()

    result["heatmap_file"] = str(
        HEATMAP_FILE.relative_to(BASE_DIR)
    )

    return result


if __name__ == "__main__":
    import json

    output = generate_attention_heatmap()
    print(json.dumps(output, indent=4))
