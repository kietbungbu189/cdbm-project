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