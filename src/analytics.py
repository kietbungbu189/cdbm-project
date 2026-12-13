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

def table_validation(table1, table2, unique_key):
    records_matched=False
    if set(table1.columns) == set(table2.columns):
        cols = list(table1.columns)
        table2 = table2[cols]
        records_matched = (table1.shape == table2.shape
                            and table1.index.equals(table2.index)
                            and table1[unique_key].is_unique
                            and table2[unique_key].is_unique
                            and table1[unique_key].notna().all()
                            and table2[unique_key].notna().all()
                            and table1[unique_key].ne("").all()
                            and table2[unique_key].ne("").all()
                            and table1[unique_key].equals(table2[unique_key]))
    return records_matched



def investigate_erasedbypandas(table, table_link, unique_key_investigate_erasedbypandas):
    file_data = []
    with open(table_link, mode="r") as file:
        reader = csv.DictReader(file)
        for a in reader:
            file_data.append(a)
    table_raw = pd.DataFrame(file_data)
    if not table_validation(table, table_raw, unique_key_investigate_erasedbypandas):
        raise ValueError("data drifting")
#Method 1
    this_is_to_do = (table_raw != "") & (table.isna())
    this_is_to_do2 = (table_raw != "") & (table.notna()) & (table_raw!=table.astype("str")) 
#1.1
#    for index, row in this_is_to_do.iterrows():
#        if row.any():
#            print(index)
#    print(this_is_to_do.sum(axis=0))
    print(this_is_to_do2.sum(axis=0))
#1.2
    suspected_columns = table.loc[:,this_is_to_do.any(axis=0)] 
    suspected_columns2 = table.loc[:,this_is_to_do2.any(axis=0)]   
    for column in suspected_columns2.columns:
        print(column)
        audit1 = table_raw.loc[this_is_to_do2[column], column].rename(f"raw{column}")
        audit2 = table.loc[this_is_to_do2[column], column].rename(f"converted{column}")
        print(pd.concat([audit1, audit2], axis=1).value_counts())
#Method 2
#    raw_blanks = (table_raw == "").sum(axis=0)
#    pandas_blanks = (table.isna()).sum(axis=0)
#:, + axis=0 compare each column from 1 to the next 
#    suspected_columns = table.loc[:,raw_blanks<pandas_blanks]
    return suspected_columns, suspected_columns2

