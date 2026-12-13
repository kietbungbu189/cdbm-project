import pandas as pd

def extract_phrm(path, dtype_mapping=None):
    a = pd.read_csv(path, dtype = dtype_mapping)
    return a

