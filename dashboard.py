import streamlit as st
import pandas as pd
from scripts.extract import extract_data
from scripts.transform import transform_data

st.set_page_config(page_title="💊 Dashboard Medicaments BDPM", layout="wide")
st.title("💊 Dashboard Medicaments BDPM")

# ---- Étape 1 : Extraction ----
st.subheader("🔹 Extraction des données")
try:
    CIS_bdpm_df, CIS_CIP_bdpm_df, CIS_COMPO_bdpm_df, CIS_CPD_bdpm_df = extract_data()
    st.success("✅ Données extraites avec succès !")
except Exception as e:
    st.error(f"❌ Erreur lors de l'extraction. Utilisation de données d'exemple.\n{e}")
    
    # Exemple minimal pour tester le dashboard
    CIS_bdpm_df = pd.DataFrame({
        "cis_code": ["CIS001", "CIS002"],
        "denomination_du_medicament": ["MedA", "MedB"],
        "form_pharmaceutique": ["Comprimé", "Sirop"],
        "titulaire": ["Pharma1", "Pharma2"],
        "survaillance_reinforce": ["Non", "Oui"]
    })
    CIS_CIP_bdpm_df = pd.DataFrame({
        "cis_code": ["CIS001", "CIS002"],
        "cip7_code": ["1111111", "2222222"],
        "cip13_code": ["1111111111111", "2222222222222"],
        "livelle_de_apresentation": ["Boîte 10", "Flacon 100ml"],
        "date_De_commerce": pd.to_datetime(["2022-01-01", "2023-01-01"]),
        "prix_publique": [10.5, 20.0],
        "price_prive": [9.5, 19.0]
    })
    CIS_COMPO_bdpm_df = pd.DataFrame({
        "cis_code": ["CIS001", "CIS002"],
        "pharma_element": ["SubstanceA", "SubstanceB"],
        "code_de_substance": ["SA001", "SB002"],
        "nom_de_substance": ["SubA", "SubB"],
        "dosage": ["50mg", "100mg"],
        "component_nature": ["Actif", "Actif"],
        "num_de_liason": ["1", "2"]
    })
    CIS_CPD_bdpm_df = pd.DataFrame({
        "cis_code": ["CIS001", "CIS002"],
        "condition_d_prescription": ["Ordonnance", "Libre"]
    })

# ---- Étape 2 : Transformation ----
st.subheader("🔹 Transformation des données")
try:
    df_final = transform_data(CIS_bdpm_df, CIS_CIP_bdpm_df, CIS_COMPO_bdpm_df, CIS_CPD_bdpm_df)
    st.success("✅ Données transformées avec succès !")
except Exception as e:
    st.error(f"❌ Erreur lors de la transformation : {e}")
    df_final = pd.DataFrame()

# ---- Étape 3 : Analyse ----
st.subheader("🔹 Analyse des données")
if not df_final.empty:
    st.metric("Nombre de médicaments uniques", df_final["denomination_du_medicament"].nunique())
    st.metric("Nombre total de CIP", df_final["cip13_code"].nunique())

    st.subheader("Top titulaires")
    top_titulaires = df_final.groupby("titulaire")["denomination_du_medicament"].nunique().sort_values(ascending=False)
    st.bar_chart(top_titulaires)
else:
    st.info("ℹ️ Aucune donnée disponible pour l'analyse.")
