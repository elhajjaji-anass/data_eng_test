from scripts.extract import extract_data
from scripts.load import load_data
from scripts.transform import transform_data
 

if __name__ == '__main__' :
 CIS_bdpm_df, CIS_CIP_bdpm_df, CIS_COMPO_bdpm_df, CIS_CPD_bdpm_df = extract_data()
 df = transform_data()
 dff = load_data()
