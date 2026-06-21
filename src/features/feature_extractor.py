import pandas as pd


def extract_features(df):
    try:
        df = df.dropna(subset=["srcip", "dstip", "dsport", "Stime", "Ltime"])

        df["Stime"] = pd.to_numeric(df["Stime"], errors="coerce")
        df["Ltime"] = pd.to_numeric(df["Ltime"], errors="coerce")
        df = df.dropna(subset=["Stime", "Ltime"])

        features = df.groupby("srcip").agg(
            connections=("dstip", "count"),
            unique_destinations=("dstip", "nunique"),
            unique_ports=("dsport", "nunique"),
            start_time=("Stime", "min"),
            end_time=("Ltime", "max")
        ).reset_index()

        features["time_window"] = features["end_time"] - features["start_time"]
        features["time_window"] = features["time_window"].replace(0, 1)

        features["scan_rate"] = (
            features["connections"] / features["time_window"]
        )

        print(
            f"  Features extracted for {len(features):,} unique source IPs."
        )

        return features

    except Exception as e:
        print(f"Feature Extraction Error: {e}")
        return pd.DataFrame()