# neurokam.github.io
NEUROKAM – African digital health initiative dedicated to community-based neurology, prevention, rehabilitation, accessibility and inclusion.

## Site officiel bilingue

Le site est statique et autonome. Aucun outil de compilation, cookie publicitaire, service payant ou compte supplémentaire n’est nécessaire.

### Prévisualiser et mettre à jour

1. Sur GitHub, choisir la branche de travail puis **Code → Download ZIP**. Décompresser et ouvrir index.html. Pour vérifier aussi la page 404 et la copie dans le presse-papiers, lancer localement `python3 -m http.server 8000` dans le dossier et ouvrir http://localhost:8000/.
2. Sur une branche de travail, ouvrir index.html puis cliquer sur le crayon. Modifier le texte entre les balises. Répéter dans en/index.html pour la traduction. Conserver les identifiants de section communs. Valider avec **Commit changes**.
3. Pour les actualités et documents, rechercher la section documentation. Ajouter les documents publics validés dans assets/ et utiliser des liens relatifs (assets/ en français, ../assets/ en anglais). Anonymiser les fichiers et leurs métadonnées. Dater les nouvelles. Ajouter les pages supplémentaires à sitemap.xml.
4. Dans contact, remplacer l’avis d’attente dès validation des coordonnées. Ajouter des liens mailto et des liens officiels vers les réseaux dans les deux langues. Les modèles sont copiés localement et ne transmettent rien.
5. Pour la galerie, ajouter les captures WebP anonymisées dans assets/. Dans assets/site.js remplacer `const slides=[]` par une liste comme `const slides=[{file:"accueil.webp",fr:"Accueil du prototype",en:"Prototype home screen"}]`. Adapter la description au contenu et séparer les objets par des virgules. Tester les deux boutons.
6. Les styles se trouvent dans assets/site.css. Le symbole proposé est dans assets/logo.svg. Les images soins.webp et share.jpg dérivent du même visuel généré par IA et ne représentent aucun membre de l’équipe. Vérifier les droits et consentements avant toute substitution.

### Validation et publication

Tester les deux langues, les liens, le clavier et les petits écrans. Vérifier les textes médicaux avec l’équipe. Ouvrir une pull request vers main. Après validation, choisir **Merge pull request → Confirm merge**. GitHub Pages publie main depuis la racine. Suivre **Actions → pages build and deployment**, puis vérifier https://neurokam.github.io/ et /en/ ainsi qu’une adresse inexistante. Pour annuler une mise en ligne, utiliser **Revert** sur la pull request fusionnée puis valider la nouvelle pull request.
