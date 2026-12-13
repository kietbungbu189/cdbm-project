import pandas as pd
import numpy as np
import math
    
def clean_table(
    table: pd.DataFrame, 
    cleaning_map=None,
    columns_fillna=None,
    columns_numeric_float=None,
    columns_numeric_int=None,
    columns_string=None,
    columns_datetime=None,
    columns_categorical=None
):

    table = table.copy()

#check headers:
#method 1: (for example)
#    table.rename(columns={
#        "gender  Male": "gender Male"
#    })

#method 2:
#    cleanned_headers = []
#    for header in table.columns:
#        a = "_".join(header.lower().split())
#        cleanned_headers.append(a)
#    table.columns = cleanned_headers

#method 3:
    table.columns = list(map(lambda column: column.strip().lower().replace(' ', '_'), table.columns))
    
#drop empty records:
#    table = table.dropna()
    columns_filna = columns_fillna
#Method 1
#    table[columns] = table[columns].fillna()

#Method 2
    if columns_fillna:    
        for column in columns_fillna:
#filtered_supplier = dim_supplier_withSKU.loc[dim_supplier_withSKU.SKU.isin(to_order)]
            for key2, row2 in table.loc[:,column].items():
                if pd.isna(row2):
                    table.loc[key2, column] = 0

#check numeric data type:(float)
    columns_numeric_float = columns_numeric_float
    if columns_numeric_float:
        for column in columns_numeric_float:
            this_is_to_do1 = table[column].apply(lambda a: pd.isna(a) or (isinstance(a, (int, float)) and math.isfinite(a) and not np.signbit(a)))
            if not this_is_to_do1.all():
                raise ValueError("some float numerical records are of invalid data type")
#check numeric data type:(int)
    columns_numeric_int = columns_numeric_int
    if columns_numeric_int:
        for column in columns_numeric_int:
            this_is_to_do2 = table[column].apply(lambda a: pd.isna(a) or (isinstance(a, (int, float)) and math.isfinite(a) and not np.signbit(a) and a % 1 == 0))
            if not this_is_to_do2.all():
                raise ValueError("some int numerical records are of invalid data type")
#check str data type:
#method 1:
    if columns_string:
        for column in columns_string:
            table[column] = table[column].astype("string").str.strip()
        if cleaning_map:
            table[column] = table[column].replace(cleaning_map)
    elif columns_string:
        for column in columns_string:
            table[column] = table[column].astype("string").str.strip()

#method 2:
#    cleanned_schools = []
#    for key1, row1 in table.iterrows():
#        table['school'][key1] = " ".join(table['school'][key1].split().title())
#        table['location'][key1] = " ".join(table['location'][key1].split().title())
#    table['school'] = table['school'].replace(cleanning_map2)
#    table['location'] = table['location'].replace(cleanning_map1)
        
#check date/time data type:
#Keep dates in ISO format
    if columns_datetime:
        for column in columns_datetime:
            converted = pd.to_datetime(table[column], errors="raise")
            this_is_to_do3 = converted.isna() & table[column].notna()
            if not (~this_is_to_do3).all(axis=0):
                raise ValueError("error")
            table[column] = converted
    if columns_categorical:
        for column in columns_categorical:
            table[column] = table[column].astype("category")
    return table

def remap_categorical(table, target_columns, mapping):
    table = table.copy()
    this_is_to_do = table[target_columns].isna() | table[target_columns].isin(mapping.keys())
    if not this_is_to_do.all().all():
        raise ValueError("invalid values for remapping")
    for column in target_columns:
        table[column] = table[column].replace(mapping)
    return table