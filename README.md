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
 ### Création repository et push local vers git 
        - git init 
        - git remote 
 ### création de l'environnement python 
        - python -m venv venv
 ### activation de l'environnement python 
        - venv\Scripts\activate
 ### Installation librairies 
        - pip install pymongo pandas
 ### Fichier requirements.txt 
        - dnspython==2.8.0
        - numpy==2.4.2
        - pandas==3.0.1
        - pymongo==4.16.0
        - python-dateutil==2.9.0.post0
        - six==1.17.0
        - tzdata==2025.3

## Logique de la migration sans docker

### Étapes du script
1. **Lecture** : `pandas.read_csv()` charge tout le CSV en DataFrame.  
2. **Nettoyage** : 
   - suppression doublons (`drop_duplicates()`)
   - normalisation noms (`title()`)
   - conversion types (`int()`, `float()`)
   - montants négatifs → 0
3. **Transformation** : chaque ligne CSV → document MongoDB structuré :
   ```python
   {
     "patient_info": { "name": "...", "age": 30 },
     "medical": { "condition": "Cancer" },
     "admission": { "date": "2024-01-31" },
     "billing": { "amount": 18856.28 }
   }
4. **Insertion** `insert_many()` envoie tous les documents d'un coup (batch)
5. **Stats** agrégation MongoDB sur conditions médicales 

## Logique de la migration avec docker

### Lancement docker
 `docker-compose up --build -d`
 `docker logs migration_healthcare` 
### Interface web : http://localhost:8081 (admin / pass)