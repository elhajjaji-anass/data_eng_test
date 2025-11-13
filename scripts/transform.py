import pandas as pd

def transform_data(CIS_bdpm_df, CIS_CIP_bdpm_df, CIS_COMPO_bdpm_df, CIS_CPD_bdpm_df):
    """
    Transformation sécurisée des fichiers BDPM.
    Retourne un DataFrame final prêt pour analyse.
    """

    # ---- Table CIS_bdpm ----
    if not CIS_bdpm_df.empty:
        if 'denomination_du_medicament' in CIS_bdpm_df.columns:
            CIS_bdpm_df['denomination_du_medicament'] = CIS_bdpm_df['denomination_du_medicament'].fillna("Unknown")
        if 'date_de_amm' in CIS_bdpm_df.columns:
            CIS_bdpm_df['date_de_amm'] = pd.to_datetime(CIS_bdpm_df['date_de_amm'], errors='coerce')
    else:
        CIS_bdpm_df = pd.DataFrame(columns=['cis_code', 'denomination_du_medicament', 'form_pharmaceutique', 'titulaire', 'survaillance_reinforce'])

    # ---- Table CIS_CIP_bdpm ----
    if not CIS_CIP_bdpm_df.empty:
        for col in ['livelle_de_apresentation', 'date_De_commerce', 'prix_publique', 'price_prive']:
            if col in CIS_CIP_bdpm_df.columns:
                if 'date' in col.lower():
                    CIS_CIP_bdpm_df[col] = pd.to_datetime(CIS_CIP_bdpm_df[col], errors='coerce')
                else:
                    CIS_CIP_bdpm_df[col] = CIS_CIP_bdpm_df[col].fillna("0")
    else:
        CIS_CIP_bdpm_df = pd.DataFrame(columns=['cis_code', 'cip7_code', 'cip13_code'])

    # ---- Table CIS_COMPO_bdpm ----
    if not CIS_COMPO_bdpm_df.empty:
        for col in ['pharma_element', 'nom_de_substance', 'component_nature', 'num_de_liason']:
            if col in CIS_COMPO_bdpm_df.columns:
                CIS_COMPO_bdpm_df[col] = CIS_COMPO_bdpm_df[col].fillna("Unknown")
    else:
        CIS_COMPO_bdpm_df = pd.DataFrame(columns=['cis_code', 'pharma_element', 'code_de_substance', 'nom_de_substance', 'dosage'])

    # ---- Table CIS_CPD_bdpm ----
    if CIS_CPD_bdpm_df.empty:
        CIS_CPD_bdpm_df = pd.DataFrame(columns=['cis_code', 'condition_d_prescription'])

    # ---- Merge ----
    df_final = CIS_bdpm_df.merge(CIS_CIP_bdpm_df, on='cis_code', how='left')
    df_final = df_final.merge(CIS_COMPO_bdpm_df, on='cis_code', how='left')
    df_final = df_final.merge(CIS_CPD_bdpm_df, on='cis_code', how='left')

    # ---- Colonnes finales (existantes uniquement) ----
    final_columns = [
        "cis_code", "denomination_du_medicament", "form_pharmaceutique", "cip7_code",
        "titulaire", "survaillance_reinforce", "cip13_code", "pharma_element",
        "code_de_substance", "nom_de_substance", "dosage", "condition_d_prescription"
    ]
    existing_columns = [col for col in final_columns if col in df_final.columns]
    df_final = df_final[existing_columns]

    print("✅ Données transformées avec succès. Taille finale :", df_final.shape)
    return df_final
