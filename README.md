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

## Modifier assets/contenus.js

Sur GitHub, ouvrir assets → contenus.js → crayon sur une branche dédiée. Remplacer uniquement les valeurs entre guillemets. Garder les virgules et les crochets. Cliquer sur Commit changes. Les listes vides sont masquées. Pour plusieurs éléments, séparer les objets par une virgule. Les chemins sont relatifs à assets/. Les contenus sont publics dès leur envoi sur GitHub.

- email, telephone (préfixe + et espaces), whatsapp (chiffres seuls avec indicatif), ville et site pilotent les liens. Modifier aussi les textes de secours des pieds de page HTML si ces données changent, pour les lecteurs sans JavaScript. En cas de changement de domaine, mettre à jour sitemap, robots et métadonnées.
- reseaux : insérer dans [] un objet {nom:"LinkedIn", url:"URL HTTPS officielle"}. Facebook, LinkedIn et YouTube ont une icône automatique. Les autres liens utilisent une flèche.
- formulaire : saisir le lien HTTPS officiel après vérification de sa confidentialité. Les contacts directs restent accessibles. Ne jamais demander de dossier médical.
- promoteur : photo contient le nom du portrait professionnel autorisé dans assets/. Les champs fr et en contiennent la biographie. Pour les autres membres, profils accepte {nom:"Nom autorisé", photo:"portrait.webp", fr:"Rôle et biographie", en:"Role and biography", url:"URL professionnelle"}. Photo et lien facultatifs.
- actualites : {date:"AAAA-MM-JJ", fr:"Information vérifiée", en:"Verified news", url:"URL officielle"}. Lien facultatif. Mettre la plus récente en premier.
- objectifs : changer les valeurs numériques sans guillemets. Les cibles sont prévisionnelles. Tenir à jour les textes statiques de secours dans impact.html et en/impact.html ainsi que la date de revue.
- documents : {file:"fiche.pdf", fr:"Fiche technique (PDF)", en:"Technical brief (PDF)"}. Tester le téléchargement dans les deux langues avant fusion.

## Ressources mobiles nécessaires

1. Fournir logo-officiel.svg ou logo-officiel.png transparent, idéalement 1024 × 1024 ou plus, icône de l’application et déclinaisons sur fonds clair et sombre. Fournir la charte (couleurs, polices avec licence, icônes) ou les fichiers de thème. Pour la couverture, exporter une copie PNG fidèle dans assets/logo-officiel.png. Remplacer ensuite les favicons vides, intégrer le logo aux en-têtes et pieds de page et adapter assets/share.jpg et les métadonnées. Aucun symbole provisoire ne doit être réintroduit.
2. Fournir les captures PNG originales du prototype 2.0 sans cadre, en résolution native, sans données personnelles ni notifications. Indiquer module, version, langue et fonction réellement disponible. Autre possibilité, donner accès au dépôt mobile avec branche, instructions de lancement et données de démonstration anonymes. Ne pas fournir de clé privée.
3. Convertir les captures en WebP sans perte si le résultat est plus léger, par exemple avec cwebp -lossless accueil.png -o accueil.webp. Vérifier les textes à taille réelle. Dans captures, ajouter un objet par écran, par exemple {theme:"accueil", file:"accueil.webp", fr:"Légende vérifiée", en:"Verified caption"}. Clés possibles : accueil, prevention, avc, epilepsie, aidants, readaptation, inclusion, langues, horsligne, autres. Les commentaires sont dans assets/site.js. Les faire valider avec les captures. Réviser prototype.html dans les deux langues pour préciser les fonctions confirmées. video accepte une URL de démonstration sous-titrée.

## Catalogue bilingue

La source outils/catalogue.py réutilise les textes du site. Ne pas mettre d’épreuve dans le dépôt. Prévoir Python, Playwright et Chromium. Depuis la racine, lancer python3 -m http.server 8081 --bind 127.0.0.1 puis, dans un second terminal, python3 outils/catalogue.py ../epreuves --epreuve. Les deux HTML et PDF de contrôle restent hors du site.

Après intégration du logo et des captures validées, lancer python3 outils/catalogue.py ../final sans option. Le catalogue présente les trois premières captures. Vérifier la couverture, les légendes, les sauts de page et la date de revue. Après validation du promoteur uniquement, déposer les quatre fichiers dans assets/ puis remplir catalogue avec fr et en pour les noms HTML, pdfFr et pdfEn pour les noms PDF. Les liens apparaissent sur la page Partenariats lorsque les quatre valeurs sont présentes.

## Limites

Les composants dynamiques nécessitent JavaScript. Les messages s’ouvrent dans la messagerie du visiteur et restent sous son contrôle. Vérifier les mentions légales avec un professionnel. Le visuel d’accueil et l’image de partage sont des illustrations générées par IA avec personnages fictifs. Ils ne représentent aucun membre de l’équipe.
