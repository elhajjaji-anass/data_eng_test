import pandas as pd
import os

def extract_data():
    """
    Extraction sécurisée des fichiers BDPM.
    Retourne 4 DataFrames, même si certains fichiers posent problème.
    Gère CSV, TSV, TXT et Parquet.
    """
    files = {
        "CIS_bdpm": "data/CIS_bdpm.csv",
        "CIS_CIP_bdpm": r"data\CIS_CIP_bdpm.parquet",
        "CIS_COMPO_bdpm": "data/CIS_COMPO_bdpm.csv",
        "CIS_CPD_bdpm": r"data\CIS_CPD_bdpm.txt"
    }

    dataframes = {}

    for key, path in files.items():
        if os.path.exists(path):
            try:
                if path.endswith(".csv") or path.endswith(".txt"):
                    # Détecter automatiquement le séparateur
                    sep = "\t" if path.endswith(".txt") else ","
                    df = pd.read_csv(path, sep=sep, encoding="latin1", dtype=str, on_bad_lines='warn')
                elif path.endswith(".parquet"):
                    df = pd.read_parquet(path)
                else:
                    raise ValueError(f"Format non supporté pour {path}")

                print(f"✅ {key} chargé : {df.shape}")
                dataframes[key] = df
            except Exception as e:
                print(f"❌ Erreur lors du chargement de {key} :", e)
                dataframes[key] = pd.DataFrame()
        else:
            print(f"❌ Fichier manquant : {path}")
            dataframes[key] = pd.DataFrame()

    return (
        dataframes["CIS_bdpm"],
        dataframes["CIS_CIP_bdpm"],
        dataframes["CIS_COMPO_bdpm"],
        dataframes["CIS_CPD_bdpm"]
    )
