
#Where is dollar exposure concentrated?
from src.config import RAW_CSV_BE
from src.config import RAW_CSV_PR
from src. config import RAW_CSV_IN
from src.config import RAW_CSV_OU
from src.extract import extract_phrm
from src.validate import star_schema
from src.validate import connect_tables
from src.transform import clean_table
import numpy as np
from src.load import export_csv
from src.config import DIM_BENE_VIEW
from src.config import FACT_IN_VIEW
from src.config import FACT_OU_VIEW
from src.analytics import data_profiling
from src.transform import remap_categorical
from src.config import GENDER_MAPPING
from src.config import RACE_MAPPING
from src.config import RENALDISEASE_MAPPING
from src.config import CHRONICDISEASE_MAPPING
from src.validate import investigate_erasedbypandas
from src.config import CLINICAL_CODE_MAPPING
from src.extract import extract_from_parquet
from src.config import STAGING_PARQUET_BE
from src.config import STAGING_PARQUET_PR
from src.config import STAGING_PARQUET_IN
from src.config import STAGING_PARQUET_OU
from src.load import export_parquet
from src.validate import investigate_erasedbypandas2
from src.config import GEOGRAPHICAL_CODE_MAPPING
from src.analytics import check_true_missing
import matplotlib.pyplot as plt

def main():

#1 establish work
    dim_bene = extract_phrm(RAW_CSV_BE, dtype_mapping=GEOGRAPHICAL_CODE_MAPPING)
    dim_pro = extract_phrm(RAW_CSV_PR)
    fact_in = extract_phrm(RAW_CSV_IN, dtype_mapping=CLINICAL_CODE_MAPPING)
    fact_ou = extract_phrm(RAW_CSV_OU, dtype_mapping=CLINICAL_CODE_MAPPING)

#2 identifiers - ID's
    keyd1=keyf11=keyf21='BeneID'
    keyd2=keyf22=keyf12='Provider'
#validate warehouse
    star_schema(dim_bene, dim_pro, fact_in, fact_ou, keyd1, keyd2, keyf11, keyf12, keyf21, keyf22)

#validate
    sus_columns1 = investigate_erasedbypandas(dim_bene, RAW_CSV_BE, 'BeneID')
    print(sus_columns1)
    sus_columns2 = investigate_erasedbypandas(dim_pro, RAW_CSV_PR, 'Provider')
    print(sus_columns2)
    sus_columns3 = investigate_erasedbypandas(fact_in, RAW_CSV_IN, 'ClaimID')
    print(sus_columns3)
    sus_columns4 = investigate_erasedbypandas(fact_ou, RAW_CSV_OU, 'ClaimID')
    print(sus_columns4)

    dim_bene = clean_table(dim_bene)
    dim_pro = clean_table(dim_pro)
    fact_in = clean_table(fact_in)
    fact_ou = clean_table(fact_ou)

#output
    df_dict = dict(zip(['dim_beneficiary', 'dim_provider', 'fact_inpatien', 'fact_outpatient'], [dim_bene, dim_pro, fact_in, fact_ou]))

#    for name, table in df_dict.items():
#        print(name)
#        print(f"data type: \n{table.dtypes}")
#        print(f"number of rows, columns: {np.shape(table)}")
##        print(f"item size: {table.itemsize}")
#        print(f"item size: {table.memory_usage(deep=True)}")
#        print(f"type: {type(table)}")
#        print(f"missing value: {table.isna().sum()}")

#3Datetime:
#3.1 dim_beneficiary
    dim_bene = clean_table(dim_bene, columns_datetime=['dob', 'dod'])
#3.2 fact_inpatient
    fact_in = clean_table(fact_in, columns_datetime=['claimstartdt', 'claimenddt', 'admissiondt', 'dischargedt'])
#3.3 fact_outpatient
    fact_ou = clean_table(fact_ou, columns_datetime=['claimstartdt', 'claimenddt'])

#testview
#    export_csv(fact_ou, FACT_OU_VIEW)
#    print(f"data type {fact_ou.dtypes}")

#4Categorical encoding
#4.1 data inspect/data profiling
    columns_categorical_main = [
        "gender",
        "race",
        "state",
        "county",
        "renaldiseaseindicator"
    ]
    columns_categorical_main2 = [
        "chroniccond_alzheimer",
        "chroniccond_heartfailure",
        "chroniccond_kidneydisease",
        "chroniccond_cancer",
        "chroniccond_obstrpulmonary",
        "chroniccond_depression",
        "chroniccond_diabetes",
        "chroniccond_ischemicheart",
        "chroniccond_osteoporasis",
        "chroniccond_rheumatoidarthritis",
        "chroniccond_stroke"
    ]
    columns_categorical_main_transform = [
        "gender",
        "race",
        "renaldiseaseindicator"
    ]
    data_profiling(dim_bene, columns_categorical_main)
#4.2 categorical remap
    dim_bene = remap_categorical(dim_bene, ['gender'], GENDER_MAPPING)
    dim_bene = remap_categorical(dim_bene, ['race'], RACE_MAPPING)
    dim_bene = remap_categorical(dim_bene, ['renaldiseaseindicator'], RENALDISEASE_MAPPING)
#4.3 verify categorical remap
    data_profiling(dim_bene, columns_categorical_main)
#4.4 apply
    dim_bene = clean_table(dim_bene, columns_categorical=columns_categorical_main_transform)
#4.5 validate again
    data_profiling(dim_bene, columns_categorical_main)
#4.6 apply for the rest
    dim_bene = remap_categorical(dim_bene, columns_categorical_main2, CHRONICDISEASE_MAPPING)
    dim_bene = clean_table(dim_bene, columns_categorical=columns_categorical_main2)
    data_profiling(dim_bene, columns_categorical_main2)

#5string 
    columns_string_main = [
        "clmdiagnosiscode_1",
        "clmdiagnosiscode_2",
        "clmdiagnosiscode_3",
        "clmdiagnosiscode_4",
        "clmdiagnosiscode_5",
        "clmdiagnosiscode_6",
        "clmdiagnosiscode_7",
        "clmdiagnosiscode_8",
        "clmdiagnosiscode_9",
        "clmdiagnosiscode_10",
        "clmprocedurecode_1",
        "clmprocedurecode_2",
        "clmprocedurecode_3",
        "clmprocedurecode_4",
        "clmprocedurecode_5",
        "clmprocedurecode_6"
    ]

    fact_ou = clean_table(fact_ou, columns_string=columns_string_main)
    fact_in = clean_table(fact_in, columns_string=columns_string_main)

#AFTER ALL CLEANING: test parquet
    export_parquet(dim_bene, STAGING_PARQUET_BE)
    export_parquet(dim_pro, STAGING_PARQUET_PR)
    export_parquet(fact_ou, STAGING_PARQUET_OU)
    export_parquet(fact_in, STAGING_PARQUET_IN)
    dim_bene2 = extract_from_parquet(STAGING_PARQUET_BE)
    dim_pro2 = extract_from_parquet(STAGING_PARQUET_PR)
    fact_in2 = extract_from_parquet(STAGING_PARQUET_IN)
    fact_ou2 = extract_from_parquet(STAGING_PARQUET_OU)
#investigate
    missing1, changed1, dtype_changed1 = investigate_erasedbypandas2(table=dim_bene, table_link_table=dim_bene2, unique_key_investigate_erasedbypandas='beneid')
    print("Missing-value changes:", missing1.columns.tolist())
    print("Value changes:", changed1.columns.tolist())
    print("Dtype changes:", dtype_changed1.columns.tolist())
#validate
    if len(missing1.columns) > 0:
        raise ValueError("Missing-value integrity violated")

    if len(changed1.columns) > 0:
        raise ValueError("Value integrity violated")

    if len(dtype_changed1.columns) > 0:
        raise ValueError("Data type integrity violated")

    investigate_erasedbypandas2(table=dim_pro, table_link_table=dim_pro2, unique_key_investigate_erasedbypandas='provider')
    investigate_erasedbypandas2(table=fact_in, table_link_table=fact_in2, unique_key_investigate_erasedbypandas='claimid')
    investigate_erasedbypandas2(table=fact_ou, table_link_table=fact_ou2, unique_key_investigate_erasedbypandas='claimid')

#ANALYTICS:
    all_tables = {
        "dim_bene": dim_bene,
        "dim_pro": dim_pro,
        "fact_in": fact_in,
        "fact_ou": fact_ou
    }
    check_true_missing(all_tables)

if __name__ == "__main__":
    main()

