import pandas as pd

def validate_csv(csv_path):
    df = pd.read_csv(csv_path)
    assert "score" in df.columns and "classification" in df.columns
    print("CSV validation passed.")