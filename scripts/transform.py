import pandas as pd
#from extract import extract_data

def transform_data(): 
    #----handling missing values----

    #---Table 1---
    CIS_bdpm_df['denomination_du_medicament'] = CIS_bdpm_df['denomination_du_medicament'].fillna("Unknown")
    CIS_bdpm_df['date_de_amm'] = pd.to_datetime(['date_de_amm'])

    #---Table 2----
    CIS_CIP_bdpm_df['livelle_de_apresentation'] = CIS_CIP_bdpm_df['livelle_de_apresentation'].fillna("Unknown")
    CIS_CIP_bdpm_df['date_De_commerce'] = pd.to_datetime(CIS_CIP_bdpm_df['date_De_commerce'])
    CIS_CIP_bdpm_df['prix_publique'] = CIS_CIP_bdpm_df['prix_publique'].fillna(0)
    CIS_CIP_bdpm_df['price_prive'] = CIS_CIP_bdpm_df['price_prive'].fillna(CIS_CIP_bdpm_df['price_prive'].mean())

    #----Table 3----

    CIS_COMPO_bdpm_df['pharma_element'] = CIS_COMPO_bdpm_df['pharma_element'].fillna("Unknown")
    CIS_COMPO_bdpm_df['nom_de_substance'] = CIS_COMPO_bdpm_df['nom_de_substance'].fillna("Unknown")
    CIS_COMPO_bdpm_df['component_nature'] = CIS_COMPO_bdpm_df['component_nature'].fillna("Unknown")
    CIS_COMPO_bdpm_df['num_de_liason'] = CIS_COMPO_bdpm_df['num_de_liason'].fillna(0)

    #----Fusion Tables--------

    df_1 = CIS_bdpm_df.merge(CIS_CIP_bdpm_df, on= 'cis_code', how = 'left')
    df_2 = df1.merge(CIS_COMPO_bdpm_df, on = 'cis_code', how = 'left')
    df_final = df_2.merge(CIS_CPD_bdpm_df, on = 'cis_code', how ='left')

    return df_final


    