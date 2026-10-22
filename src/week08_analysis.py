import pandas as pd


def summarize_groups(
    data: pd.DataFrame
) -> pd.DataFrame:
    """Summarize score statistics by group."""
    return (
        data.groupby(
            "group"
        )["score"]
        .agg(
            n="count",
            mean="mean",
            sd="std"
        )
        .reset_index()
    )