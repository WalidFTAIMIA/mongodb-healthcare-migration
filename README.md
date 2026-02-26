# Migration des données médicales vers MongoDB

## Objectif
- Migrer le fichier `healthcare_dataset.csv` vers une base de données MongoDB.
- Conteneuriser MongoDB et le script de migration avec Docker.
- Préparer une documentation et une présentation pour le client.

## Structure du projet (en cours)
- `data/` : fichiers de données (CSV, etc.)
- `scripts/` : scripts Python (migration, tests)
- `docs/` : schémas, notes, documentation


## Installation 
   ### création de l'environnement python 
        - python -m venv venv
   ### activation de l'environnement python 
        - venv\Scripts\activate
   ### Installation librairies 
        - pip install pymongo pandas
   ### Fichier requirements.txt 
        - pymongo
        - pandas
