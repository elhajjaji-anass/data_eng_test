import pandas as pd

def extract_data():
    """
    Extraction des fichiers CSV BDPM avec gestion des lignes mal formées.
    """
    try:
        # ---- CIS_bdpm ----
        CIS_bdpm_df = pd.read_csv(
            "data/CIS_bdpm.csv",
            sep="\t",                # ou ";" selon ton fichier
            encoding="latin1",
            dtype=str,
            on_bad_lines='skip'      # ignore les lignes mal formées
        )

        # ---- CIS_CIP_bdpm ----
        CIS_CIP_bdpm_df = pd.read_csv(
            "data/CIS_CIP_bdpm.csv",
            sep="\t",
            encoding="latin1",
            dtype=str,
            on_bad_lines='skip'
        )

        # ---- CIS_COMPO_bdpm ----
        CIS_COMPO_bdpm_df = pd.read_csv(
            "data/CIS_COMPO_bdpm.csv",
            sep="\t",
            encoding="latin1",
            dtype=str,
            on_bad_lines='skip'
        )

        # ---- CIS_CPD_bdpm ----
        CIS_CPD_bdpm_df = pd.read_csv(
            "data/CIS_CPD_bdpm.csv",
            sep="\t",
            encoding="latin1",
            dtype=str,
            on_bad_lines='skip'
        )

        print("✅ Données extraites avec succès.")
        return CIS_bdpm_df, CIS_CIP_bdpm_df, CIS_COMPO_bdpm_df, CIS_CPD_bdpm_df

    except Exception as e:
        print(f"❌ Une erreur est survenue dans le pipeline : {e}")
        raise
