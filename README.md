# NEUROKAM · Site institutionnel

Site statique bilingue pour GitHub Pages, sans compilation, API payante ni base de données. Le site V2 présente une application encore au stade du prototype. Les cibles du pilote ne sont pas des résultats.

## Mettre à jour sur GitHub

1. Dans Code, ouvrir le sélecteur de branche main et créer une branche de travail.
2. Pour ajouter des fichiers, ouvrir assets puis Add file → Upload files. Utiliser des noms courts sans espaces, en minuscules. Vérifier les droits, anonymiser les captures, retirer les métadonnées sensibles avant tout dépôt. Même les branches sont publiques.
3. Ouvrir assets/contenus.js puis le crayon. Remplacer les valeurs vides selon les exemples ci-dessous. Cliquer sur Commit changes. Vérifier les deux langues avant fusion.
4. Pour modifier les textes, éditer le fichier HTML à la racine et son équivalent dans en/. Garder les balises. La date de revue et les neuf cibles sont dans impact.html. Actualiser aussi le bloc stade dans index.html et impact.html. Si les fonctionnalités sont confirmées, préciser les modules existants dans prototype.html et adapter son introduction et ses métadonnées.
5. Pour une page supplémentaire, dupliquer un fichier dans chaque langue, adapter titre, description, liens canonical, alternate et og, puis modifier les menus, pieds de page et sitemap.xml. Le HTML est autonome sur chaque page.
6. Tester avec Code → Download ZIP, décompresser puis ouvrir index.html. Pour les tests complets, lancer python3 -m http.server 8000 dans le dossier et ouvrir http://localhost:8000/. Vérifier navigation clavier, smartphone, liens, bascule FR/EN, contraste, téléchargements et consentements.
7. Ouvrir une pull request vers main. Attendre la validation du promoteur. Après accord, Merge pull request → Confirm merge. Vérifier Actions → pages build and deployment puis https://neurokam.github.io/ et /en/. Pour annuler une fusion, utiliser Revert et valider la nouvelle pull request.

## Fichier assets/contenus.js

Conserver les guillemets et virgules. Dans chaque liste vide [], insérer des objets séparés par une virgule. Les exemples sont des modèles à compléter hors production. Garder les champs vides tant que les ressources manquent. Les fichiers sont relatifs à assets/. Les liens doivent être des URL HTTPS vérifiées.

- email : adresse officielle seule. whatsapp : numéro professionnel au format international, chiffres seuls. reseaux : objets {nom:"Nom", url:"URL"}.
- formulaire : URL du formulaire bénévole externe. Vérifier l’accès public, l’information sur la confidentialité et ne demander aucune donnée de santé. Une fois renseigné, le lien remplace le message de fermeture.
- captures : {file:"module.webp", fr:"Description précise du module", en:"Specific module description"}. Légende bilingue et agrandissement automatiques. video : URL de démonstration sous-titrée.
- profils : {nom:"Nom autorisé", photo:"portrait.webp", fr:"Rôle et biographie", en:"Role and biography", url:"URL"}. Photo et lien professionnel facultatifs.
- actualites : {date:"AAAA-MM-JJ", fr:"Information vérifiée", en:"Verified news", url:"URL"}. Lien facultatif. Placer la plus récente en premier.
- documents : {file:"catalogue.pdf", fr:"Catalogue (PDF)", en:"Catalogue (PDF)"}. Ajouter de même fiche technique, note conceptuelle, présentation institutionnelle et rapports. Tester chaque fichier. La rubrique apparaît dans partenaires.html.

Les documents, profils, actualités, contacts, vidéo et captures sont générés uniquement si renseignés et si JavaScript fonctionne. Le contenu éditorial reste lisible sans JavaScript. Les modèles de contact sont copiés localement. Aucun message envoyé par le site.

## Validation avant publication

Faire relire les textes de santé et les traductions. Compléter le statut de l’éditeur, les mentions légales et la politique de confidentialité avec un conseil compétent, notamment avant l’ouverture de tout formulaire externe. Ne publier aucune donnée de patient. Le symbole est provisoire. Les images soins.webp, soins-mobile.webp et share.jpg sont issues du même visuel généré par IA avec personnages fictifs.
