# API Iris : un service conteneurisé et observable

Projet final de Cloud Computing, ESEO M1, 2026-2027.

## Besoin
Un étudiant en botanique veut savoir : « À quoi ressemblent les fleurs d'une espèce d'iris,
et quelle est la longueur moyenne de leurs pétales ? »

## Architecture

```
Poste ──8081──> API FastAPI (api:8000) <──/metrics── Prometheus (9090) <── Grafana (3000)
```

| Composant | Rôle | Adresse locale |
|---|---|---|
| api | Répond aux questions et compte les requêtes | http://127.0.0.1:8081 |
| prometheus | Collecte `/metrics` toutes les 5 s | http://127.0.0.1:9090 |
| grafana | Affiche trafic, erreurs et latence | http://127.0.0.1:3000/d/api-iris |

## Prérequis
Docker avec Docker Compose, et Git. Python 3 sur l'hôte sert uniquement au script de trafic
(optionnel : les appels peuvent aussi être faits avec curl).

## Données
- Le mode démo utilise `data/iris_demo.csv` : **60 lignes synthétiques**, sans compte ni jeton.
  Ce ne sont pas des mesures réelles.
- Pour le régénérer : `python3 scripts/generate_data.py`
- Source dont le schéma s'inspire : Fisher, R. (1936). Iris, UCI Machine Learning Repository,
  https://doi.org/10.24432/C56C76, licence CC BY 4.0. Consulté en janvier 2027.

## Démarrage

```bash
docker compose up --build -d
docker compose ps
curl http://127.0.0.1:8081/health
```

## Exemples d'appels

| Appel | Résultat attendu |
|---|---|
| `/health` | 200, `{"status":"ok"}` |
| `/flowers?species=setosa&limit=2` | 200, `total: 20` et 2 fleurs dans `items` |
| `/stats?species=setosa` | 200, `{"species":"setosa","count":20,"mean_petal_length":1.49}` |
| `/stats?species=rose` | 404, espèce inconnue |
| `/flowers?species=setosa&limit=0` | 422, `limit` doit être entre 1 et 100 |

Exemple : `curl "http://127.0.0.1:8081/stats?species=setosa"`

## Monitoring
1. Générer du trafic valide et invalide (60 s) : `python3 scripts/trafic.py`
2. Cible : http://127.0.0.1:9090/targets doit afficher `api` en **UP**.
3. Dashboard (chargé automatiquement) : http://127.0.0.1:3000/d/api-iris
4. Les trois panneaux :
   - **Trafic** : requêtes métier par seconde.
   - **Erreurs** : réponses 4xx et 5xx par seconde.
   - **Latence p95** : 95 % des requêtes sont traitées en moins de cette durée.

`/health` et `/metrics` ne sont pas comptés dans le trafic.

## Arrêt
```bash
docker compose down
```

## Preuves
Voir le dossier `docs/`.

## Version remise
```bash
git clone https://github.com/chayma-saad/projet-cloud_chaima_saad.git
cd projet-cloud_chaima_saad
git checkout v1.0
```
