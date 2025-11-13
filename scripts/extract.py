import pandas as pd

def extract_data(): 

    CIS_bdpm_df = pd.read_csv('https://data-eng-interviews.s3.eu-west-3.amazonaws.com/CIS_bdpm.txt', header=None, dtype=str, encoding="latin1")
    CIS_CIP_bdpm_df = pd.read_parquet('https://data-eng-interviews.s3.eu-west-3.amazonaws.com/CIS_CIP_bdpm.parquet',header=None, dtype=str, encoding="latin1")
    CIS_COMPO_bdpm_df = pd.read_csv('https://data-eng-interviews.s3.eu-west-3.amazonaws.com/CIS_COMPO_bdpm.csv', header=None, dtype=str, encoding="latin1")
    CIS_CPD_bdpm_df = pd.read_csv('https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_CPD_bdpm.txt', header=None, dtype=str, encoding="latin1")

    return CIS_bdpm_df, CIS_CIP_bdpm_df, CIS_COMPO_bdpm_df, CIS_CPD_bdpm_df
