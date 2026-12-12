"""Step 2: load and clean the dataset (CSV or JSON)."""
import pandas as pd


def load_dataset(path: str) -> pd.DataFrame:
    """Read a CSV/JSON file, normalise columns, drop empty and duplicate rows."""
    if path.lower().endswith(".json"):
        df = pd.read_json(path)
    else:
        df = pd.read_csv(path)

    # Case-insensitive column names so 'Question'/'question' both work
    df.columns = [str(c).strip().lower() for c in df.columns]
    if not {"question", "answer"}.issubset(df.columns):
        raise ValueError(
            f"Dataset needs 'Question' and 'Answer' columns, found: {list(df.columns)}"
        )

    df = df[["question", "answer"]].copy()
    df = df.dropna(subset=["question", "answer"])
    for col in ("question", "answer"):
        df[col] = df[col].astype(str).str.strip()
    df = df[(df["question"] != "") & (df["answer"] != "")]

    # Remove duplicates (case-insensitive on the question)
    df = df.loc[~df["question"].str.lower().duplicated()].reset_index(drop=True)
    return df
