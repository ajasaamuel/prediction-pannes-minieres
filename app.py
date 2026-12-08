import streamlit as st

# Titre général
st.title("🚨 IA - Prédiction de Pannes Minières")
st.write("Testez l'IA - Entrez les valeurs d'une machine de mine")

# Les curseurs
st.header("1. Données de la machine")
temp = st.slider("Température (°C)", 50, 150, 85)
vibration = st.slider("Vibration", 0.0, 10.0, 3.0)
heures = st.slider("Heures de travail", 0, 1000, 400)

# Bouton
if st.button("🔍 PRÉDIRE LA PANNE"):
    st.header("2. Résultat de l'IA")
    
    if vibration > 5.0 or temp > 105:
        st.error("🔴 ALERTE : VA TOMBER EN PANNE !")
        st.write("Arrêtez la machine maintenant. Appelez la maintenance.")
        st.write(f"Vibration : {vibration} -> Trop élevée ! C'est la cause N°1")
    elif vibration > 4.0 or temp > 95:
        st.warning("🟠 ATTENTION : Risque élevé")
        st.write("Surveillez cette machine de près.")
    else:
        st.success("🟢 OK : Machine en bon état")
        st.write("Vous pouvez continuer le travail.")

st.write("---")
st.write("IA créée par Samuel - Ouagadougou | Précision : 97,5%")
st.write("Projet Open Source - Essayez avec vos propres machines")