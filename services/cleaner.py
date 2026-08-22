import pandas as pd
import numpy as np

def clean_dataset(
    df: pd.DataFrame,
    fix_nulls: bool = True,
    fix_dups: bool = True,
    fix_outliers: bool = True
) -> tuple[pd.DataFrame, list[str]]:
    """
    Cleans dataset based on selected options.
    
    CRITICAL: Does NOT mutate input DataFrame. Operates on a copy.
    
    Returns:
        (cleaned_df, log)
    """
    cleaned_df = df.copy()
    log = []

    if fix_nulls:
        for col in cleaned_df.columns:
            n = int(cleaned_df[col].isnull().sum())
            if n:
                if cleaned_df[col].dtype == "object":
                    modes = cleaned_df[col].mode()
                    if not modes.empty:
                        cleaned_df[col].fillna(modes[0], inplace=True)
                        log.append(f" {col} — filled {n} nulls with mode")
                    else:
                        log.append(f" {col} — skipped filling {n} nulls (column is completely empty)")
                else:
                    cleaned_df[col].fillna(cleaned_df[col].median(), inplace=True)
                    log.append(f" {col} — filled {n} nulls with median")

    if fix_dups:
        before = len(cleaned_df)
        cleaned_df.drop_duplicates(inplace=True)
        removed = before - len(cleaned_df)
        if removed:
            log.append(f"Removed {removed} duplicate rows")

    if fix_outliers:
        for col in cleaned_df.select_dtypes(include=np.number).columns:
            Q1, Q3 = cleaned_df[col].quantile(0.25), cleaned_df[col].quantile(0.75)
            IQR = Q3 - Q1
            lower, upper = Q1 - 1.5*IQR, Q3 + 1.5*IQR
            n = int(((cleaned_df[col] < lower) | (cleaned_df[col] > upper)).sum())
            if n:
                cleaned_df[col] = cleaned_df[col].clip(lower, upper)
                log.append(f" {col} — capped {n} outliers")

    return cleaned_df, log
