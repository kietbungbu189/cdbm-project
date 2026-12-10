from pathlib import Path
import sqlite3
import pandas as pd

def export_csv(table, path):
    table.to_csv(path, index=False)