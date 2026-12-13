import pandas as pd
import functools
import numpy as np
import math
import csv
import matplotlib.pyplot as plt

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

def check_true_missing(all_tables):
    for name, table in all_tables.items():
        print(name)

        print("Missing values:")
        print(table.isna().sum())

        print("Missing percentage:")
        print(table.isna().mean() * 100)
        if "operatingphysician" in table.columns:
            dim_pro = all_tables['dim_pro']
            table = table.merge(
            dim_pro[["provider", "potentialfraud"]],
            on="provider",
            how="left",
            validate="many_to_one"
        )
            if table["potentialfraud"].isna().any():
                raise ValueError("Missing provider classification")
            table["operatingphysician_missing"] = (
            table["operatingphysician"].isna().astype(int)
        )
            missing_analysis = (
            table.groupby("potentialfraud", observed=True)
            ["operatingphysician_missing"].mean() * 100
        )

            missing_analysis.plot(
            kind="barh",
            color="teal"
        )

            plt.title(f"Missing Operating Physician Information - {name}")
            plt.xlabel("Missing information (%)")
            plt.ylabel("Provider fraud classification")
            plt.xlim(0, 100)
            plt.show()




