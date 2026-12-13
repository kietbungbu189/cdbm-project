import pandas as pd
import functools
import numpy as np
import math
import csv

def data_profiling(table, target_columns=None):
    if target_columns:
        print("DATA TYPES:")
        print(f"data type {table[target_columns].dtypes}")
        print("\nCARDINALITY:")
        for column in target_columns:
            print(f"unique values {column} {table[column].nunique(dropna=False)}")
        print("\nALL VALUES & FREQUENCY/OBSERVATIONS:")
        for column in target_columns:
            print(f"value counts: {table.groupby(column, dropna=False).size()}")
    else:
        print("nothing to check")    



