import pandas as pd
import numpy as np

def detect_missing(df: pd.DataFrame) -> tuple[int, pd.DataFrame]:
    """
    Calculates total missing cells count and per-column missing summary.
    
    Returns:
        (total_missing_count, missing_df)
    """
    total_missing = int(df.isnull().sum().sum())
    missing = df.isnull().sum()
    missing_df = missing[missing > 0].reset_index()
    if not missing_df.empty:
        missing_df.columns = ["Column", "Missing Count"]
        missing_df["% of Rows"] = (missing_df["Missing Count"] / len(df) * 100).round(2)
    else:
        missing_df = pd.DataFrame(columns=["Column", "Missing Count", "% of Rows"])
    return total_missing, missing_df


def detect_duplicates(df: pd.DataFrame) -> tuple[int, pd.DataFrame]:
    """
    Calculates total duplicate row count and returns duplicate rows DataFrame.
    
    Returns:
        (total_duplicate_count, duplicate_rows_df)
    """
    total_dups = int(df.duplicated().sum())
    dup_rows = df[df.duplicated(keep=False)]
    return total_dups, dup_rows


def detect_outliers(df: pd.DataFrame) -> tuple[int, dict[str, int]]:
    """
    Calculates total numeric outlier cells and per-column outlier count using IQR (1.5 * IQR).
    
    Returns:
        (total_outlier_count, outlier_cols_dict)
    """
    outlier_count = 0
    outlier_cols = {}
    num_cols = df.select_dtypes(include=np.number).columns

    for col in num_cols:
        Q1, Q3 = df[col].quantile(0.25), df[col].quantile(0.75)
        IQR = Q3 - Q1
        n = int(((df[col] < Q1 - 1.5*IQR) | (df[col] > Q3 + 1.5*IQR)).sum())
        if n:
            outlier_cols[col] = n
            outlier_count += n

    return outlier_count, outlier_cols


def get_column_outliers(df: pd.DataFrame, col: str) -> pd.DataFrame:
    """
    Returns outlier rows for a specific column using IQR method.
    """
    if col not in df.columns or not np.issubdtype(df[col].dtype, np.number):
        return pd.DataFrame()

    Q1, Q3 = df[col].quantile(0.25), df[col].quantile(0.75)
    IQR = Q3 - Q1
    outlier_rows = df[(df[col] < Q1 - 1.5*IQR) | (df[col] > Q3 + 1.5*IQR)]
    return outlier_rows
