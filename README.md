# NEUROKAM · Site institutionnel 3.0

Site statique bilingue de neurologie communautaire à Bobo-Dioulasso, Burkina Faso. Le site présente le prototype Android 2.0 en bêta. Le pilote est en préparation. Les cibles doivent être confirmées.

- [Audit initial](docs/AUDIT.md) et [changements](CHANGELOG.md)
- [Guide de maintenance](docs/MAINTENANCE.md)
- [Autorisations et ressources manquantes](docs/ASSETS_REQUIRED.md)
- [Partenariats et architecture privée](docs/PARTNERSHIP_GUIDELINES.md)
- [Contrôles et mesures](docs/TEST_REPORT.md)
- [Validation, publication et retour arrière](docs/DEPLOYMENT.md)

Les pages françaises sont à la racine et leurs équivalents dans en/. Les pages HTML, les médias et les scripts locaux sont servis directement par GitHub Pages sans compilation. Les commandes techniques se lancent depuis la racine du dépôt. Pour une prévisualisation locale, utiliser `python3 -m http.server 8081 --bind 127.0.0.1` puis ouvrir http://localhost:8081/.

Le dépôt entier est public, y compris les branches et l’historique. Aucun APK de test, contrat, secret, dossier médical ou document commercial confidentiel ne doit y entrer.
