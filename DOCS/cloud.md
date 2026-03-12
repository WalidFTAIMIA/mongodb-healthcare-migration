# Documentation : Migration MongoDB vers AWS Cloud

## 1. PC vs Serveur vs Cloud

| PC | Serveur | Cloud AWS |
|----|---------|-----------|
| Ordi perso | Machine physique entreprise | Serveur virtuel scalable |
| Arrêt = DB morte | Panne = inaccessible | 99.99% uptime, backups auto |
| 1 utilisateur | Équipe locale | Accès mondial, API |
| Gratuit (matos) | 500€/mois | ~0.10€/Go/mois |

**Avantage cloud** : DB 24/7, scalable, surveillée.

## 2. Créer compte AWS (5 min)

1. aws.amazon.com → "Créer compte gratuit"
2. Email + mot de passe → Code vérif
3. Infos perso + carte bancaire
4. Plan Basic (gratuit)
5. **Free Tier** : 12 mois gratuit (750h/mois)

**Sécurité** : MFA + IAM users.

## 3. Tarifs AWS 2026 (votre DB ~1Go)

- **S3 stockage** : 0.10€/Go/mois → 0.10€
- **DocumentDB** : 0.082€/DCU-heure → 15-20€/mois
- **EC2 Free Tier** : Gratuit 750h/mois
- **Total estimé** : **20€/mois** (vs 500€ serveur)

## 4. Services MongoDB AWS

### Amazon DocumentDB (RECOMMANDÉ)
- Compatible MongoDB 5.0 (même code Python)
- Serverless, backups auto, multi-AZ
- Prix : 0.082€/DCU-h + 0.10€/Go

### ECS (Docker)
- Push image Docker → ECR → ECS Fargate
- Prix : 0.04€/vCPU-h

**Choix** : DocumentDB (managed, facile).

## 5. Sauvegardes & Surveillance

**Sauvegardes** :
- DocumentDB : Auto 1-35 jours, S3
- Gratuit jusqu'à taille DB

**Surveillance** :
- CloudWatch : CPU, connexions, alertes SMS
- Logs temps réel

## Pitch client

"Passez à AWS DocumentDB : 
- Même code migration Python
- DB accessible partout 
- Backups auto + alertes
- Scale auto (x10 patients OK)
- **20€/mois**"

---

