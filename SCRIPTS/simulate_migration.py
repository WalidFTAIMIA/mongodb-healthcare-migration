import pandas as pd
import json
from pymongo import MongoClient

def lire_et_inserer_premier_patient(csv_path):
    print("Lecture du premier patient...")
    
    # Lire le CSV
    df = pd.read_csv(csv_path, nrows=2)
    
    # Premier patient
    premier_patient = df.iloc[0]
    
    # Transformer en document MongoDB
    document = {
        "patient_info": {
            "name": premier_patient["Name"],
            "age": int(premier_patient["Age"]),
            "gender": premier_patient["Gender"],
            "blood_type": premier_patient["Blood Type"]
        },
        "medical": {
            "condition": premier_patient["Medical Condition"],
            "doctor": premier_patient["Doctor"],
            "hospital": premier_patient["Hospital"],
            "medication": premier_patient["Medication"],
            "test_results": premier_patient["Test Results"]
        },
        "admission": {
            "date": premier_patient["Date of Admission"],
            "type": premier_patient["Admission Type"],
            "room_number": int(premier_patient["Room Number"]),
            "discharge_date": premier_patient["Discharge Date"]
        },
        "billing": {
            "insurance_provider": premier_patient["Insurance Provider"],
            "amount": float(premier_patient["Billing Amount"])
        }
    }
    
    print("Document MongoDB généré :")
    print(json.dumps(document, indent=2))
    
    # Connexion MongoDB
    print("\n Connexion à MongoDB...")
    client = MongoClient("mongodb://localhost:27017/")
    
    # Test de connexion
    client.admin.command('ping')
    print("MongoDB connecté !")
    
    # Base et collection
    db = client["healthcare_db"]
    collection = db["patients"]
    
    # Insérer
    result = collection.insert_one(document)
    print(f"\n Document inséré avec ID : {result.inserted_id}")
    
    # Vérifier qu'il est bien là
    patient_recu = collection.find_one({"_id": result.inserted_id})
    print("\n Document stocké dans MongoDB :")
    print(json.dumps(patient_recu, default=str, indent=2))
    
    # Fermer
    client.close()
    print("\n Tout est parfait !")

if __name__ == "__main__":
    csv_path = "data/healthcare_dataset.csv"
    
    try:
        lire_et_inserer_premier_patient(csv_path)
    except FileNotFoundError:
        print("Fichier CSV non trouvé dans data/")
    except Exception as e:
        print(f"Erreur : {e}")
