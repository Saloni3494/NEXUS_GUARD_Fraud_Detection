"""Automated Random Forest Gini feature importance check for NexusGuard."""

from __future__ import annotations

import argparse
import logging
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
logger = logging.getLogger("Feature-Engineering")

BANK_FEATURES = [
    "F115", "F321", "F527", "F531", "F670", "F1692", "F2082",
    "F2122", "F2582", "F2678", "F2737", "F2956", "F3043",
    "F3836", "F3887", "F3889", "F3891", "F3894",
]

DEFAULT_TOP_K = 100
DEFAULT_MIN_IMPORTANCE = 0.0


def find_exact_column(feature_name: str, column_set: set[str]) -> str | None:
    """Return the exact matching column name ('F115' or '115'), never a substring match."""
    if feature_name in column_set:
        return feature_name
    raw_id = feature_name[1:] if feature_name.startswith("F") else feature_name
    if raw_id in column_set:
        return raw_id
    return None


def load_dataset(dataset_csv: Path, graph_path: Path) -> tuple[pd.DataFrame, pd.Series] | None:
    """Load features and labels from DataSet.csv or fall back to processed_graph.pt."""
    if dataset_csv.exists():
        logger.info("Loading high-dimensional dataset from %s...", dataset_csv)
        df = pd.read_csv(dataset_csv)

        if "3924" in df.columns:
            target_col = "3924"
        elif "F3924" in df.columns:
            target_col = "F3924"
        else:
            target_col = df.columns[-1]

        logger.info("Identified target variable: %s", target_col)
        X = df.drop(columns=[target_col])
        y = df[target_col]
        return X, y

    if graph_path.exists():
        logger.warning("DataSet.csv not found. Falling back to precompiled tensors at %s", graph_path)
        import torch

        data = torch.load(graph_path, map_location="cpu", weights_only=False)
        X_tensor = data.x.numpy()
        y_tensor = data.y.numpy()

        X = pd.DataFrame(X_tensor, columns=[f"F{i}" for i in range(X_tensor.shape[1])])
        y = pd.Series(y_tensor, name="target")
        logger.info("Loaded %d nodes with %d features from PyG graph.", X.shape[0], X.shape[1])
        return X, y

    logger.error(
        "Neither %s nor %s was found. Ensure data is present in shared-data/.",
        dataset_csv,
        graph_path,
    )
    return None


def verify_bank_features(
    importance_df: pd.DataFrame,
    bank_features: list[str],
    top_k: int = DEFAULT_TOP_K,
    min_importance: float = DEFAULT_MIN_IMPORTANCE,
) -> dict[str, Any]:
    """Check each bank-highlighted feature against actual Random Forest Gini rank and importance."""
    n_features = len(importance_df)
    uniform_baseline = (1.0 / n_features) if n_features > 0 else 0.0
    column_set = set(importance_df["Feature"].astype(str))
    lookup = {
        str(row.Feature): (int(row.Rank), float(row.Importance))
        for row in importance_df.itertuples(index=False)
    }

    results: list[dict[str, Any]] = []
    counts = {
        "VERIFIED": 0,
        "LOW_SIGNAL": 0,
        "ZERO_IMPORTANCE": 0,
        "MISSING": 0,
    }

    for bf in bank_features:
        actual_col = find_exact_column(bf, column_set)
        if actual_col is None:
            status = "MISSING"
            rank = None
            importance = None
            ratio = None
        else:
            rank, importance = lookup[actual_col]
            ratio = (importance / uniform_baseline) if uniform_baseline > 0 else 0.0
            if importance <= 0.0:
                status = "ZERO_IMPORTANCE"
            elif importance > min_importance and rank <= top_k:
                status = "VERIFIED"
            else:
                status = "LOW_SIGNAL"

        counts[status] += 1
        results.append(
            {
                "requested_feature": bf,
                "matched_column": actual_col,
                "rank": rank,
                "importance": importance,
                "ratio_vs_uniform": ratio,
                "status": status,
            }
        )

    return {
        "criteria": {
            "method": "RandomForest Gini (mean decrease in impurity)",
            "top_k": top_k,
            "min_importance": min_importance,
            "total_features": n_features,
            "uniform_baseline": uniform_baseline,
        },
        "counts": counts,
        "results": results,
    }


def run_feature_analysis(
    dataset_csv: Path | None = None,
    graph_path: Path | None = None,
    top_k: int = DEFAULT_TOP_K,
    min_importance: float = DEFAULT_MIN_IMPORTANCE,
) -> dict[str, Any] | None:
    if top_k < 1:
        raise ValueError(f"top_k must be >= 1, got {top_k}")
    if min_importance < 0:
        raise ValueError(f"min_importance must be >= 0, got {min_importance}")

    logger.info("=" * 60)
    logger.info("NEXUS_GUARD: Random Forest Gini Feature Importance Check")
    logger.info("=" * 60)

    shared_dir = Path(__file__).parent.parent / "shared-data"
    csv_path = dataset_csv if dataset_csv is not None else shared_dir / "DataSet.csv"
    pt_path = graph_path if graph_path is not None else shared_dir / "processed_graph.pt"

    loaded = load_dataset(csv_path, pt_path)
    if loaded is None:
        return None
    X, y = loaded

    if y.nunique() < 2:
        logger.error("Target column contains fewer than 2 classes; cannot train classifier.")
        return None

    # Stratified split to preserve class imbalance
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )

    logger.info("Training Random Forest (Gini/MDI importance, class_weight='balanced')...")
    rf_model = RandomForestClassifier(
        n_estimators=100,
        class_weight="balanced",
        max_depth=10,
        random_state=42,
        n_jobs=-1,
    )
    rf_model.fit(X_train, y_train)

    holdout_auc: float | None = None
    if y_test.nunique() > 1:
        y_prob = rf_model.predict_proba(X_test)[:, 1]
        holdout_auc = float(roc_auc_score(y_test, y_prob))
        logger.info("Holdout test ROC-AUC (RF sanity check): %.4f", holdout_auc)
    else:
        logger.warning("Holdout split has a single class; skipping ROC-AUC sanity check.")

    importance_df = (
        pd.DataFrame(
            {
                "Feature": [str(col) for col in X.columns],
                "Importance": rf_model.feature_importances_,
            }
        )
        .sort_values(by="Importance", ascending=False, kind="mergesort")
        .reset_index(drop=True)
    )
    importance_df["Rank"] = np.arange(1, len(importance_df) + 1)

    top_features = importance_df.head(30)
    logger.info("\n" + "=" * 60)
    logger.info("TOP 30 FEATURES BY RANDOM FOREST GINI IMPORTANCE")
    logger.info("=" * 60)
    for row in top_features.itertuples(index=False):
        logger.info("#%4d %10s : %.6f", row.Rank, row.Feature, row.Importance)

    effective_top_k = min(top_k, len(importance_df))
    verification = verify_bank_features(
        importance_df=importance_df,
        bank_features=BANK_FEATURES,
        top_k=effective_top_k,
        min_importance=min_importance,
    )

    logger.info("\n" + "=" * 60)
    logger.info("BANK-HIGHLIGHTED FEATURE CHECK (Problem Statement Features)")
    logger.info(
        "Criterion: exact column match, Gini importance > %.6f, and rank <= %d/%d (uniform=%.6f)",
        min_importance,
        effective_top_k,
        len(importance_df),
        verification["criteria"]["uniform_baseline"],
    )
    logger.info("=" * 60)

    for item in verification["results"]:
        status = item["status"]
        bf = item["requested_feature"]
        if status == "MISSING":
            logger.warning("[MISSING]         %-6s - Not found in feature matrix.", bf)
        else:
            msg = (
                f"[{status:<15}] {bf:<6} (col={item['matched_column']}) - "
                f"rank {item['rank']}/{len(importance_df)}, "
                f"importance={item['importance']:.6f}, "
                f"vs_uniform={item['ratio_vs_uniform']:.2f}x"
            )
            if status == "VERIFIED":
                logger.info(msg)
            else:
                logger.warning(msg)

    counts = verification["counts"]
    total = len(BANK_FEATURES)
    logger.info(
        "\nSummary: VERIFIED=%d/%d | LOW_SIGNAL=%d/%d | ZERO_IMPORTANCE=%d/%d | MISSING=%d/%d",
        counts["VERIFIED"], total,
        counts["LOW_SIGNAL"], total,
        counts["ZERO_IMPORTANCE"], total,
        counts["MISSING"], total,
    )
    logger.info(
        "Note: Gini (MDI) importance is a tree-based heuristic and can be biased toward "
        "high-cardinality/correlated features; treat these ranks as screening evidence only."
    )

    verification["holdout_auc"] = holdout_auc
    verification["top_30"] = top_features.to_dict(orient="records")
    return verification


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Evaluate bank-highlighted features using Random Forest Gini importance."
    )
    parser.add_argument(
        "--top-k",
        type=int,
        default=DEFAULT_TOP_K,
        help=f"Maximum rank (1-indexed) required to mark a feature VERIFIED (default: {DEFAULT_TOP_K}).",
    )
    parser.add_argument(
        "--min-importance",
        type=float,
        default=DEFAULT_MIN_IMPORTANCE,
        help=(
            "Strict lower bound on Gini importance required to mark a feature VERIFIED "
            f"(default: {DEFAULT_MIN_IMPORTANCE})."
        ),
    )
    parser.add_argument("--data-csv", type=Path, default=None, help="Optional path to DataSet.csv.")
    parser.add_argument(
        "--graph-path", type=Path, default=None, help="Optional path to processed_graph.pt."
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    result = run_feature_analysis(
        dataset_csv=args.data_csv,
        graph_path=args.graph_path,
        top_k=args.top_k,
        min_importance=args.min_importance,
    )
    if result is None:
        raise SystemExit(1)
