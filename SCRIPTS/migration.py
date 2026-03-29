"""
Migration complète : healthcare_dataset.csv → MongoDB
"""

import pandas as pd
import os
from pymongo import MongoClient
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)

def nettoyer_patient(ligne):
    return {
        "patient_info": {
            "name": ligne["Name"].title(),
            "age": int(ligne["Age"]),
            "gender": ligne["Gender"],
            "blood_type": ligne["Blood Type"]
        },
        "medical": {
            "condition": ligne["Medical Condition"],
            "doctor": ligne["Doctor"],
            "hospital": ligne["Hospital"],
            "medication": ligne["Medication"],
            "test_results": ligne["Test Results"]
        },
        "admission": {
            "date": ligne["Date of Admission"],
            "type": ligne["Admission Type"].title(),
            "room_number": int(ligne["Room Number"]),
            "discharge_date": ligne["Discharge Date"]
        },
        "billing": {
            "insurance_provider": ligne["Insurance Provider"],
            "amount": max(0.0, float(ligne["Billing Amount"]))
        }
    }

def trouver_csv():
    """Cherche le CSV selon l'environnement (Docker ou local)"""
    candidats = [
        "/data/csv/healthcare_dataset.csv",                                          
        "./data/healthcare_dataset.csv",                                            
        os.path.join(os.path.dirname(__file__), "../data/healthcare_dataset.csv"),
    ]
    for chemin in candidats:
        if os.path.exists(chemin):
            logger.info(f"CSV trouvé : {chemin}")
            return chemin
    return None

def migrer_complet(csv_path):
    logger.info(f"Début migration : {csv_path}")
    mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
    logger.info(f"Connexion à : {mongo_uri}")

    client = MongoClient(mongo_uri, serverSelectionTimeoutMS=30000)
    client.admin.command('ping')
    logger.info("Connexion MongoDB OK")

    db = client["healthcare_db"]
    collection = db["patients"]

    collection.drop()
    logger.info("Collection vidée avant migration")
    logger.info("Lecture complète du CSV...")
    df = pd.read_csv(csv_path)
    logger.info(f"  → {len(df)} patients à migrer")

    df_clean = df.drop_duplicates()
    logger.info(f"  → {len(df_clean)} après suppression doublons")

    documents = [nettoyer_patient(ligne) for _, ligne in df_clean.iterrows()]

    logger.info("Insertion en batch...")
    result = collection.insert_many(documents)
    logger.info(f"  → {len(result.inserted_ids)} documents insérés")

    stats = db.patients.aggregate([
        {"$group": {"_id": "$medical.condition", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 5}
    ])

    logger.info("Top 5 conditions médicales :")
    for stat in stats:
        logger.info(f"  - {stat['_id']}: {stat['count']}")

    client.close()
    logger.info("Migration TERMINÉE !")

if __name__ == "__main__":
    csv_path = trouver_csv()

    if csv_path is None:
        print("Fichier CSV introuvable")
    else:
        try:
            migrer_complet(csv_path)
        except Exception as e:
            logger.error(f"Erreur : {e}")