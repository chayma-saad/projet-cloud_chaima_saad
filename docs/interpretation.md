# Interprétation de la démonstration (1er janvier 2027)

- **Trafic** : le script envoie un peu moins de 2 requêtes par seconde pendant 60 s.
- **Erreurs** : le panneau monte de 0 à environ 0,7 req/s vers 15:33, puis revient à 0.
  Cela correspond aux appels volontairement invalides (`species=rose` → 404, `limit=0` → 422).
- **Latence p95** : environ 5 ms. La première tranche de l'histogramme va jusqu'à 5 ms, la valeur
  est donc une estimation : les requêtes sont très rapides (petit fichier chargé en mémoire).
  La courbe s'interrompt quand il n'y a plus de requêtes à mesurer.
