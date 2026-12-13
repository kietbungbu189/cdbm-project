import pandas as pd
from src.validate import dtypemap_schema_validation

# pandas silently ignores any column name in your dictionary that does not exist in the CSV file
#-> once ignored, it automatically shifts from CLINICAL_CODE_MAPPING to guessing dtype again
def extract_phrm(path, dtype_mapping=None,is_parquet=None, parquet_path=None):
    a = pd.read_csv(path, dtype = dtype_mapping)
    if dtype_mapping:
        dtypemap_schema_validation(dtype_mapping, a)
        if is_parquet==1:
            a = a.to_parquet(parquet_path, index=False)
    return a

def extract_phrm_convertparquet(csv_table):
    a = pd.read_parquet(csv_table)
    return a

