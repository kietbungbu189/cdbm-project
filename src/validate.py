import pandas as pd
import csv

def connect_tables(left_table, right_table, key_in_left_table, key_in_right_table):
    if not right_table[key_in_right_table].is_unique:
        raise ValueError("primary key in lookup table is not unique")
    if right_table[key_in_right_table].isna().any(axis=0):
        raise ValueError("There\'s empty value in primary key")
    if left_table[key_in_left_table].isna().any(axis=0):
        raise ValueError("There\'s empty value in foreign key")
#Method 1
#    if not left_table[key_in_left_table].isin(right_table[key_in_right_table]).all(axis=0):
#        raise ValueError("Key not defined in dim table")
#Method 2
    left_table_set = set(left_table[key_in_left_table])
    right_table_set = set(right_table[key_in_right_table])
    mismatch = left_table_set-right_table_set
    return mismatch

def star_schema(dim1, dim2, fact1, fact2, keyd1, keyd2, keyf11, keyf12, keyf21, keyf22):
    a = connect_tables(fact1, dim1, keyf11, keyd1)
    b = connect_tables(fact1, dim2, keyf12, keyd2)
    c = connect_tables(fact2, dim1, keyf21, keyd1)
    d = connect_tables(fact2, dim2, keyf22, keyd2)
    if any([a,b,c,d]):
        raise ValueError("Key not defined in dim table")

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

#1.2
#    suspected_columns = table.loc[:,this_is_to_do.any(axis=0)] 
    suspected_columns2 = table.loc[:,this_is_to_do2.any(axis=0)]   
#    for column in suspected_columns2.columns:
#        print(column)
#        audit1 = table_raw.loc[this_is_to_do2[column], column].rename(f"raw{column}")
#        audit2 = table.loc[this_is_to_do2[column], column].rename(f"converted{column}")
#        print(pd.concat([audit1, audit2], axis=1).value_counts())
#Method 2
    raw_blanks = (table_raw == "").sum(axis=0)
    pandas_blanks = (table.isna()).sum(axis=0)
#:, + axis=0 compare each column from 1 to the next 
    suspected_columns = table.loc[:,raw_blanks<pandas_blanks]
    for column in suspected_columns2.columns:
        print(column)
        audit1 = table_raw.loc[this_is_to_do2[column], column].rename(f"raw{column}")
        audit2 = table.loc[this_is_to_do2[column], column].rename(f"converted{column}")
        print(pd.concat([audit1, audit2], axis=1).value_counts())
    return suspected_columns, suspected_columns2

def investigate_erasedbypandas2(table, table_link_table, unique_key_investigate_erasedbypandas):
    table_raw = table_link_table
    if not table_validation(table, table_raw, unique_key_investigate_erasedbypandas):
        raise ValueError("data drifting")
    table_raw = table_raw.loc[:, table.columns]
#Method 1
    this_is_to_do = (table_raw.isna()) != (table.isna())
    this_is_to_do2 = (table_raw.notna()) & (table.notna()) & (table_raw!=table) 
    this_is_to_do3 = table.dtypes != table_raw.dtypes
#1.1
    for index, row in this_is_to_do.iterrows():
        if row.any():
           print(index)

#1.2
    suspected_columns = table.loc[:,this_is_to_do.any(axis=0)] 
    suspected_columns2 = table.loc[:,this_is_to_do2.any(axis=0)]   
    suspected_columns3 = table.loc[:,this_is_to_do3]
    for column in suspected_columns2.columns:
        print(column)
        audit1 = table_raw.loc[this_is_to_do2[column], column].rename(f"raw{column}")
        audit2 = table.loc[this_is_to_do2[column], column].rename(f"converted{column}")
        print(pd.concat([audit1, audit2], axis=1).value_counts())
#Method 2
#    raw_blanks = (table_raw.isna()).sum(axis=0)
#    pandas_blanks = (table.isna()).sum(axis=0)
#:, + axis=0 compare each column from 1 to the next 
#    suspected_columns = table.loc[:,raw_blanks!=pandas_blanks]
    
#    this_is_to_do2 = (table_raw.notna()) & (table.notna()) & (table_raw!=table)
#    print(this_is_to_do2.sum(axis=0))
#    suspected_columns2 = table.loc[:,this_is_to_do2.any(axis=0)]
#    for column in suspected_columns2.columns:
#        print(column)
#        audit1 = table_raw.loc[this_is_to_do2[column], column].rename(f"raw{column}")
#        audit2 = table.loc[this_is_to_do2[column], column].rename(f"converted{column}")
#        print(pd.concat([audit1, audit2], axis=1).value_counts())

    return suspected_columns, suspected_columns2, suspected_columns3

def dtypemap_schema_validation(table_dtypemapping, table):
    a = set(table_dtypemapping.keys())-set(table.columns)
    if a:
        raise ValueError(f"Dianogsis-type error occurred: {a}")
    else:
#because header labels matched in a , so -> check data types in each header
        for column in table_dtypemapping.keys():
#            a2 = translator(value in table_dtypemapping) == table[column].dtypes
            a2 = pd.api.types.pandas_dtype(table_dtypemapping[column]) == table[column].dtypes
            if a2:
                pass
            else:
                raise ValueError("no keys mismatch ignored in dtype_mapping, however datatypes do not match")
        return "no issue"

    