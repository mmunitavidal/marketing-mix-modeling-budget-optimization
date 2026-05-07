"""
Marketing Mix Modeling & Budget Optimization
Reusable analysis pipeline for the Sample Media Spend dataset.

Run from the repository root:
    python src/media_mix_analysis.py
"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import RidgeCV
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


CHANNELS = [
    "Paid_Views",
    "Organic_Views",
    "Google_Impressions",
    "Email_Impressions",
    "Facebook_Impressions",
    "Affiliate_Impressions",
]


def load_data(path: str | Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["Calendar_Week"] = pd.to_datetime(df["Calendar_Week"])
    return df.sort_values(["Division", "Calendar_Week"]).reset_index(drop=True)


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["year"] = df["Calendar_Week"].dt.year
    df["month"] = df["Calendar_Week"].dt.month
    df["quarter"] = df["Calendar_Week"].dt.quarter
    df["weekofyear"] = df["Calendar_Week"].dt.isocalendar().week.astype(int)

    for channel in CHANNELS:
        df[f"{channel}_lag1"] = df.groupby("Division")[channel].shift(1)
        df[f"{channel}_lag2"] = df.groupby("Division")[channel].shift(2)
        df[f"{channel}_roll4"] = (
            df.groupby("Division")[channel]
            .transform(lambda s: s.shift(1).rolling(4).mean())
        )

    feature_cols = (
        CHANNELS
        + [f"{c}_lag1" for c in CHANNELS]
        + [f"{c}_lag2" for c in CHANNELS]
        + [f"{c}_roll4" for c in CHANNELS]
    )

    model_df = df.dropna().copy()
    for col in feature_cols + ["Sales"]:
        model_df[f"log_{col}"] = np.log1p(model_df[col])

    return model_df


def train_model(model_df: pd.DataFrame) -> tuple[Pipeline, pd.DataFrame]:
    feature_cols = (
        CHANNELS
        + [f"{c}_lag1" for c in CHANNELS]
        + [f"{c}_lag2" for c in CHANNELS]
        + [f"{c}_roll4" for c in CHANNELS]
    )
    numeric_features = [f"log_{c}" for c in feature_cols] + [
        "weekofyear",
        "month",
        "quarter",
        "year",
    ]
    categorical_features = ["Division"]

    cutoff = model_df["Calendar_Week"].quantile(0.8)
    train = model_df[model_df["Calendar_Week"] <= cutoff]
    test = model_df[model_df["Calendar_Week"] > cutoff]

    preprocess = ColumnTransformer(
        [
            ("num", StandardScaler(), numeric_features),
            ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features),
        ]
    )

    model = Pipeline(
        [
            ("preprocess", preprocess),
            ("model", RidgeCV(alphas=np.logspace(-3, 3, 20))),
        ]
    )

    model.fit(train[numeric_features + categorical_features], np.log1p(train["Sales"]))

    pred_log = model.predict(test[numeric_features + categorical_features])
    pred = np.expm1(pred_log)

    metrics = pd.DataFrame(
        [
            {
                "MAE": mean_absolute_error(test["Sales"], pred),
                "RMSE": np.sqrt(mean_squared_error(test["Sales"], pred)),
                "R2_sales": r2_score(test["Sales"], pred),
                "MAPE": np.mean(np.abs(test["Sales"] - pred) / test["Sales"]),
                "R2_log_sales": r2_score(np.log1p(test["Sales"]), pred_log),
            }
        ]
    )

    return model, metrics


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    input_path = root / "data" / "raw" / "Sample Media Spend Data.csv"
    output_dir = root / "data" / "processed"
    output_dir.mkdir(parents=True, exist_ok=True)

    raw = load_data(input_path)
    model_df = add_features(raw)
    _, metrics = train_model(model_df)

    weekly = (
        raw.groupby("Calendar_Week", as_index=False)[CHANNELS + ["Overall_Views", "Sales"]]
        .sum()
    )
    corr = raw[CHANNELS + ["Overall_Views", "Sales"]].corr()["Sales"].sort_values(
        ascending=False
    )

    weekly.to_csv(output_dir / "weekly_media_sales.csv", index=False)
    corr.reset_index().rename(
        columns={"index": "metric", "Sales": "correlation_with_sales"}
    ).to_csv(output_dir / "correlation_with_sales.csv", index=False)
    metrics.to_csv(output_dir / "model_metrics.csv", index=False)

    print("Analysis completed.")
    print(metrics.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
