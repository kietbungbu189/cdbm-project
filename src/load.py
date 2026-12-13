from pathlib import Path
import sqlite3
import pandas as pd

def export_csv(table, path):
    table.to_csv(path, index=False)

def export_parquet(table, parquet_path):
    parquet_path.parent.mkdir(parents=True, exist_ok=True)
    table.to_parquet(parquet_path, index=False)