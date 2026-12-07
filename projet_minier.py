import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# 1. ON CRÉE LES DONNÉES DE LA MINE (200 machines)
# Comme si on avait un fichier Excel de la mine
import random
random.seed(42)

donnees = []
for i in range(200):
    temp = random.randint(70, 120)
    vib = round(random.uniform(1.0, 7.0), 1)
    heures = random.randint(500, 4000)
    # Règle de la mine : si ça chauffe + ça tremble beaucoup = panne
    panne = 1 if (temp > 95 and vib > 4.0) or (heures > 3000 and vib > 3.5) else 0
    donnees.append([f"Machine_{i}", temp, vib, heures, panne])

df = pd.DataFrame(donnees, columns=['Machine','Temperature','Vibration','Heures_travail','Va_tomber_en_panne'])

# On sauvegarde en Excel pour que tu puisses le voir !
df.to_csv('mine_200.csv', index=False)
print("Fichier mine_200.csv créé ! Tu peux l'ouvrir dans Excel.")
print(df.head(10))

# 2. ON ENTRAÎNE L'IA
X = df[['Temperature','Vibration','Heures_travail']]
y = df['Va_tomber_en_panne']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier()
model.fit(X_train, y_train)

# 3. ON TESTE L'IA
predictions = model.predict(X_test)
score = accuracy_score(y_test, predictions)
print(f"\nPrécision de ton IA : {score*100:.1f}%")

# 4. ON PRÉDIT UNE NOUVELLE MACHINE
nouvelle = [[108, 5.8, 3400]]
pred = model.predict(nouvelle)
if pred[0] == 1:
    print("ALERTE : Cette machine VA TOMBER EN PANNE ! Arrêtez-la tout de suite !")
else:
    print("OK : Cette machine va bien.")
    #import matplotlib.pyplot as plt

# Graphique : Température vs Vibration, Rouge = Panne, Vert = OK
colors = df['Va_tomber_en_panne'].map({0: 'green', 1: 'red'})
plt.scatter(df['Temperature'], df['Vibration'], c=colors, alpha=0.6)
plt.xlabel('Température')
plt.ylabel('Vibration')
plt.title('Mines : Quelles machines vont casser ? Rouge = Danger')
plt.savefig('graphique_mine.png')
print("Graphique sauvegardé ! Regarde à gauche, fichier graphique_mine.png")
#plt.show()

# Qu'est-ce qui cause le plus de pannes ?
importances = model.feature_importances_
print("\nCe qui cause le plus de pannes :")
print(f"Température : {importances[0]*100:.1f}%")
print(f"Vibration : {importances[1]*100:.1f}%")
print(f"Heures de travail : {importances[2]*100:.1f}%")