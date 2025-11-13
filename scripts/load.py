import pandas as pd
import os

def load_data(df, output_path="results/medicaments_final.csv"):
  
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    try:
        df.to_csv(output_path, index=False, encoding="utf-8")
        abs_path = os.path.abspath(output_path)
        print(f"✅ Données sauvegardées dans : {abs_path}")
        return abs_path
    except Exception as e:
        print(f"❌ Erreur lors de la sauvegarde : {e}")
        return None
