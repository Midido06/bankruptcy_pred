# Bankruptcy Prediction

Projet de classification binaire à partir de ratios financiers. Le CSV brut contient 6 819 observations, dont 220 avec une faillite, et 95 variables explicatives. La cible vaut 1 pour une faillite et 0 sinon.

Source du jeu de données historique [Taiwanese Bankruptcy Prediction (UCI)](https://archive.ics.uci.edu/dataset/572/taiwanese+bankruptcy+prediction).

## Démarrage sous Windows

Dans PowerShell, depuis le dossier du projet, crée un environnement Python et lance JupyterLab.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab
```

Ouvre chaque notebook dans l'ordre et exécute toutes ses cellules.

| Fichier | Rôle |
| --- | --- |
| `01_eda.ipynb` | Examiner les données et visualiser la fréquence des faillites. |
| `02_data_cleaning.ipynb` | Valider les colonnes, retirer les doublons exacts et générer le CSV nettoyé. |
| `03_model_building.ipynb` | Comparer les modèles, choisir un seuil et évaluer le résultat sur le test. |
| `utils.py` | Fonction de nettoyage utilisée par le notebook 02. |
| `requirements.txt` | Dépendances Python. |
| `data/bankruptcy.csv` | Copie brute issue de `archive.zip`. |
| `data/bankruptcy_cleaned.csv` | CSV régénéré par le notebook 02. |

Le notebook 03 sélectionne le modèle selon l’average precision en validation croisée. Un seuil fondé sur F₂ donne la priorité au rappel. Le test utilise un découpage aléatoire stratifié et mesure la généralisation sur ce jeu de données historique.
