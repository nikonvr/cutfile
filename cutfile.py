import streamlit as st
import pandas as pd
import os

# Optimisation : Cette fonction ne s'exécute que si le fichier change
@st.cache_data
def load_data(uploaded_file):
    return pd.read_csv(uploaded_file, sep=None, engine='python')

def main():
    st.title("✂️ Échantillonneur de CSV (1 sur N)")
    st.markdown("""
    Cette application permet de réduire la taille d'un fichier CSV en ne gardant qu'une ligne sur N.
    **Le séparateur est détecté automatiquement.**
    """)

    uploaded_file = st.file_uploader("Choisissez votre fichier CSV", type=["csv", "txt"])
    n = st.number_input("Valeur de N (Garder 1 ligne sur ...)", min_value=1, value=10, step=1)

    if uploaded_file is not None:
        try:
            # Utilisation de la fonction en cache
            df = load_data(uploaded_file)
            
            st.write(f"✅ Fichier chargé. Dimensions originales : **{df.shape[0]} lignes**, {df.shape[1]} colonnes.")
            
            # On affiche seulement les 5 premières lignes pour aller vite
            with st.expander("Voir un aperçu des données originales"):
                st.dataframe(df.head())

            # Traitement
            df_sampled = df.iloc[::n, :]

            st.markdown("---")
            st.write(f"📉 Dimensions après traitement : **{df_sampled.shape[0]} lignes**.")
            
            # Préparation du nom de fichier
            original_filename = uploaded_file.name
            filename_root, filename_ext = os.path.splitext(original_filename)
            new_filename = f"{filename_root}_{n}{filename_ext}"

            # Conversion
            csv_data = df_sampled.to_csv(index=False, sep=',').encode('utf-8-sig')

            st.download_button(
                label=f"📥 Télécharger {new_filename}",
                data=csv_data,
                file_name=new_filename,
                mime='text/csv',
            )

        except Exception as e:
            st.error(f"Une erreur est survenue : {e}")
            st.info("Vérifiez que le fichier n'est pas corrompu.")

if __name__ == "__main__":
    main()
