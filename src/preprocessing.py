"""Step 3: turn each dataset row into one searchable document."""
import pandas as pd


def build_documents(df: pd.DataFrame) -> list[dict]:
    """One FAQ row = one document. 'id' keeps the link to the original row."""
    docs = []
    for i, row in df.iterrows():
        docs.append(
            {
                "id": int(i),
                "question": row["question"],
                "answer": row["answer"],
                "text": f"Question: {row['question']} Answer: {row['answer']}",
            }
        )
    return docs
