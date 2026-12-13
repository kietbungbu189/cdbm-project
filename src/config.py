from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_CSV_BE = PROJECT_ROOT / "data" / "raw" / "pharm" / "dim_beneficiary.csv"
RAW_CSV_PR = PROJECT_ROOT / "data" / "raw" / "pharm" / "dim_provider_fraud.csv"
RAW_CSV_IN = PROJECT_ROOT / "data" / "raw" / "pharm" / "fact_claims_inpatient.csv"
RAW_CSV_OU = PROJECT_ROOT / "data" / "raw" / "pharm" / "fact_claims_outpatient.csv"
LOG = PROJECT_ROOT / "logs" / "log.txt"
DIM_BENE_VIEW = PROJECT_ROOT / "notebooks" / "dim_bene_view.csv"
FACT_IN_VIEW = PROJECT_ROOT / "notebooks" / "fact_in_view.csv"
FACT_OU_VIEW = PROJECT_ROOT / "notebooks" / "fact_ou_view.csv"
STAGING_PARQUET_BE = PROJECT_ROOT / "data" / "staging" / "dim_beneficiary.parquet"
STAGING_PARQUET_PR = PROJECT_ROOT / "data" / "staging" / "dim_provier_fraud.parquet"
STAGING_PARQUET_IN = PROJECT_ROOT / "data" / "staging" / "fact_claims_inpatient.parquet"
STAGING_PARQUET_OU = PROJECT_ROOT / "data" / "staging" / "fact_claims_outpatient.parquet"
RACE_MAPPING = {
        0: "Unknown",
        1: "White",
        2: "Black",
        3: "Other",
        4: "Asian",
        5: "Hispanic",
        6: "North American Native"
}
RENALDISEASE_MAPPING = {
    "0": "No end-stage renal disease",
    "Y": "Has end-stage renal disease"
}
GENDER_MAPPING = {
    0: "Unknown",
    1: "Male",
    2: "Female"
}
CHRONICDISEASE_MAPPING = {
    1: "yes",
    2: "no"
}
CLINICAL_CODE_MAPPING = {
    f"ClmDiagnosisCode_{i}": "string"
    for i in range(1, 11)
}
CLINICAL_CODE_MAPPING.update( {
    f"ClmProcedureCode_{i}": "string"
    for i in range(1, 7)
})
GEOGRAPHICAL_CODE_MAPPING = {
    "State": "string",
    "County": "string"
}