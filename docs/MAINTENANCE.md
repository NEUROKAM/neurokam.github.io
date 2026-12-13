# Maintenir les deux langues

Sur GitHub, ouvrir **Code**, cliquer sur **main**, saisir le nom d’une branche de travail puis **Create branch**. Ouvrir le fichier, cliquer sur le crayon, effectuer le changement, puis **Commit changes**. Pour un fichier autorisé, ouvrir assets et cliquer sur **Add file → Upload files**. Employer des noms simples en minuscules. Toujours vérifier les droits et retirer les métadonnées personnelles avant envoi. Un statut masqué laisse les données publiques dans le code.

## Configuration

Dans assets/contenus.js, les listes vides restent invisibles. Ajouter les objets entre crochets en les séparant par une virgule. Les exemples de structure ci-dessous utilisent des champs vides à compléter. Les champs bilingues sont des objets avec deux textes fr et en. Les liens externes doivent être en HTTPS.

- **Coordonnées**. Modifier email, telephone, ville, site et les liens de secours des pieds de page dans les deux langues. Pour WhatsApp, contrôler le numéro avec le promoteur, puis passer whatsappConfirme à true. Dans reseaux, ajouter nom et url pour chaque compte officiel vérifié. Dans formulaire, saisir uniquement le lien validé du bénévolat.
- **Photographie**. Mettre le nom du portrait autorisé dans promoteur.photo. Pour profils, préciser nom, fr et en (responsabilités, expertise et biographie), url, photo, photoAutorisee, autorise et publie. Utiliser true pour les autorisations effectivement reçues. Contrôler le rendu au clavier et sur mobile.
- **Actualité**. Renseigner actualites selon ce modèle. Employer une date ISO, une catégorie traduite et un auteur institutionnel. Catégories possibles — prototype, langues, équipe, communauté, recherche, événements, collaborations ou partenariats. Pour ces derniers, employer type partenariat et confirme true seulement après confirmation. Pour un soutien, préciser sponsor. Vérifier le résumé fr/en, puis passer publie à true. Les trois dernières entrées apparaissent sur l’accueil et la recherche devient disponible au-delà de cinq entrées sur Actualités.

```js
{titre:{fr:"",en:""}, date:"", auteur:"", categorie:{fr:"",en:""}, type:"",
 fr:"", en:"", contenu:{fr:"",en:""}, photo:"", photoAutorisee:false,
 url:"", confirme:false, publie:false}
```

- **Partenaire**. Appliquer le circuit de validation du guide partenariats. Ajouter dans partenaires le modèle suivant. Le logo exige son propre accord. Retirer la publication dès la fin des droits, sans attendre un retrait automatique.

```js
{nom:"",url:"",categorie:{fr:"",en:""},programme:{fr:"",en:""},fr:"",en:"",
 debut:"",fin:"",confirme:false,autorise:false,publie:false,logo:"",logoAutorise:false}
```

- **Document**. Dans documents, ajouter fr et en pour les titres, description bilingue, langue, version, date, taille avec unité, file relatif à assets et finalise, autorise, publie à true après contrôle. Tester consultation et téléchargement. Les collections éditoriales sont dans ressources.html et en/ressources.html.
- **Indicateurs**. Reporter les valeurs confirmées dans objectifs et les listes HTML correspondantes des pages Impact, dans le même ordre. Pour observations et projections, documenter fr, en, periode, source et methode bilingues, puis verifie et publie. Les projections demandent des hypothèses explicites.
- **Programmes et calendrier**. Modifier les textes des deux langues dans outils/programmes.json. Conserver les clés des rubriques. Lancer `python3 outils/synchroniser.py`, examiner les différences et enregistrer le JSON avec les pages produites. Les autres traductions restent dans les pages homologues, assets/site.js et assets/contenus.js.
- **Langue supplémentaire**. Pour l’application, documenter le statut dans langues.html et en/langues.html après vérification. Respecter les neuf étapes de relecture avant diffusion. Pour une nouvelle langue du site, copier en/ dans un dossier de code langue, traduire textes, attributs, données et menus, étendre la sélection de langue dans site.js, les générateurs et contrôles, les liens réciproques, hreflang, canonicals et sitemap.
- **Démonstration**. video, presentation, documentation et apk acceptent des URL HTTPS. apkAutorise doit rester false jusqu’à autorisation de distribution, vérification de signature et contrôle de sécurité de la version publique.
- **Catalogue**. Le générateur utilise Python 3.12 ou plus récent, Playwright, Chromium, ImageMagick et le serveur local indiqué dans le README. Lancer `python3 outils/catalogue.py ../export`. Vérifier les 15 pages, les liens et les images avant de copier uniquement les quatre fichiers catalogue dans assets. Actualiser la date, la version et les tailles dans site.js. Pour chaque nouvelle capture, contrôler la barre de test sur le site et dans le PDF.
- **Publication**. Suivre DEPLOYMENT.md en conservant la validation humaine.

## Éviter un mélange de versions

Après toute modification de assets/site.css, assets/site.js ou assets/contenus.js, lancer `python3 outils/versions.py`. Enregistrer avec les ressources les pages HTML modifiées. Les liens utilisent les douze premiers caractères du SHA-256 de chaque fichier. Le contrôle de la demande de fusion vérifie ces références. Les anciennes pages HTML déjà en cache pourront rester visibles jusqu’à leur expiration. Pour une nouvelle édition du site, mettre à jour les mentions de version des pieds de page, les deux accueils et les deux rubriques Actualités. La version de l’application suit son propre calendrier.

Pour les nouvelles publications, appliquer [les règles 3.1](CONTENT_MANAGEMENT.md). Les champs titre, résumé, catégorie, auteur, date ISO et contenu complet bilingue sont nécessaires. Les anciens articles de 3.0 sont conservés dans les archives de la rubrique Actualités. Revoir la biographie du promoteur et les versions des documents avant chaque nouvelle édition.
