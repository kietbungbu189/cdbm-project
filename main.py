
#Where is dollar exposure concentrated?
from src.config import RAW_CSV_BE
from src.config import RAW_CSV_PR
from src. config import RAW_CSV_IN
from src.config import RAW_CSV_OU
from src.extract import extract_phrm
from src.transform import star_schema
from src.transform import connect_tables
from src.transform import clean_table
import numpy as np
from src.load import export_csv
from src.config import DIM_BENE_VIEW
from src.config import FACT_IN_VIEW
from src.config import FACT_OU_VIEW

def main():

#1 establish work
    dim_bene = extract_phrm(RAW_CSV_BE)
    dim_pro = extract_phrm(RAW_CSV_PR)
    fact_in = extract_phrm(RAW_CSV_IN)
    fact_ou = extract_phrm(RAW_CSV_OU)

#2 identifiers - ID's
    keyd1=keyf11=keyf21='BeneID'
    keyd2=keyf22=keyf12='Provider'
#validate warehouse
    star_schema(dim_bene, dim_pro, fact_in, fact_ou, keyd1, keyd2, keyf11, keyf12, keyf21, keyf22)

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
    export_csv(fact_ou, FACT_OU_VIEW)
    print(f"date type {fact_ou.dtypes}")

#4Categorical encoding
    

if __name__ == "__main__":
    main()

