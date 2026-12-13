import pandas as pd
from src.validate import dtypemap_schema_validation

# pandas silently ignores any column name in your dictionary that does not exist in the CSV file
#-> once ignored, it automatically shifts from CLINICAL_CODE_MAPPING to guessing dtype again
def extract_phrm(path, dtype_mapping=None, parquet_path=None):
    a = pd.read_csv(path, dtype = dtype_mapping)
    if dtype_mapping:
        dtypemap_schema_validation(dtype_mapping, a)
        a.to_parquet(parquet_path, index=False)
    return a

def extract_from_parquet(parquet):
    a = pd.read_parquet(parquet)
    return a

