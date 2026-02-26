#!/usr/bin/env python3
"""
Migration complète : healthcare_dataset.csv → MongoDB
"""

import pandas as pd
import json
from pymongo import MongoClient
from pymongo.errors import DuplicateKeyError
import logging

# Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)

def nettoyer_patient(ligne):
    """Nettoie et type les données d'un patient"""
    return {
        "patient_info": {
            "name": ligne["Name"].title(),  # Bobby JacksOn → Bobby Jackson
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
            "amount": max(0.0, float(ligne["Billing Amount"]))  # Pas de négatifs
        }
    }

def migrer_complet(csv_path):
    """Migre TOUS les patients"""
    
    logger.info(f"🚀 Début migration : {csv_path}")
    
    # Connexion MongoDB
    client = MongoClient("mongodb://localhost:27017/")
    client.admin.command('ping')
    
    db = client["healthcare_db"]
    collection = db["patients"]
    
    # Lire TOUT le CSV
    logger.info("📖 Lecture complète du CSV...")
    df = pd.read_csv(csv_path)
    logger.info(f"   → {len(df)} patients à migrer")
    
    # Nettoyer les doublons
    df_clean = df.drop_duplicates()
    logger.info(f"   → {len(df_clean)} après suppression doublons")
    
    # Transformer et insérer
    documents = [nettoyer_patient(ligne) for _, ligne in df_clean.iterrows()]
    
    logger.info("💾 Insertion en batch...")
    result = collection.insert_many(documents)
    
    logger.info(f"✅ {len(result.inserted_ids)} documents insérés")
    logger.info(f"   → Base : healthcare_db")
    logger.info(f"   → Collection : patients")
    
    # Stats rapides
    stats = db.patients.aggregate([
        {"$group": {
            "_id": "$medical.condition",
            "count": {"$sum": 1}
        }},
        {"$sort": {"count": -1}},
        {"$limit": 5}
    ])
    
    logger.info("\n📊 Top 5 conditions médicales :")
    for stat in stats:
        logger.info(f"   - {stat['_id']}: {stat['count']}")
    
    client.close()
    logger.info("🎉 Migration TERMINÉE !")

if __name__ == "__main__":
    csv_path = "data/healthcare_dataset.csv"
    
    try:
        migrer_complet(csv_path)
    except FileNotFoundError:
        print("❌ Fichier CSV non trouvé dans data/")
    except Exception as e:
        logger.error(f"❌ Erreur : {e}")
