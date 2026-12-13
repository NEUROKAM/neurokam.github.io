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
- promoteur : photo contient le nom du portrait professionnel autorisé dans assets/. Les champs fr et en contiennent la biographie. Pour les autres membres, profils accepte {autorise:true, nom:"Nom autorisé", photo:"portrait.webp", fr:"Rôle et biographie", en:"Role and biography", url:"URL professionnelle"}. Photo et lien facultatifs.
- actualites : {publie:true, date:"AAAA-MM-JJ", fr:"Information vérifiée", en:"Verified news", url:"URL officielle"}. Lien facultatif. Mettre la plus récente en premier.
- objectifs : changer les valeurs numériques sans guillemets. Les cibles sont prévisionnelles. Tenir à jour les textes statiques de secours dans impact.html et en/impact.html ainsi que la date de revue.
- documents : {autorise:true, finalise:true, file:"fiche.pdf", fr:"Fiche technique (PDF)", en:"Technical brief (PDF)"}. Tester le téléchargement dans les deux langues avant fusion.

## Ressources de la bêta Android

Source fournie par le promoteur : bf.neurokam.app, version 2.0.0-beta.1-test-optimisee, code 24. Logo extrait de drawable/neurokam_logo_v3 (256 × 256) et converti en PNG sans redessin. Les fichiers share-fr.jpg et share-en.jpg associent ce symbole au slogan. Le visuel principal du site reste une illustration générée par IA. Les illustrations du catalogue proviennent de la bêta.

Les 11 captures dans assets/ecrans proviennent d’un émulateur Android 11, affichage 720 × 1440. Les libellés restent en français et les légendes sont bilingues. Les images documentent des écrans observés sans données de patient. Elles ne prouvent ni l’efficacité clinique ni le fonctionnement de tous les services. Le numéro d’urgence intégré à la bêta doit être vérifié pour chaque territoire.

Pour ajouter un écran, utiliser uniquement une capture réelle, sans données personnelles. Ne jamais déposer l’APK dans le dépôt public. Convertir en WebP sans perte, garder les proportions, puis renseigner le champ captures. Clés possibles : accueil, prevention, avc, epilepsie, carnet, aidants, readaptation, inclusion, langues, horsligne, autres. Les textes de présentation figurent dans assets/site.js. Le champ video accepte une URL de démonstration sous-titrée.

## Catalogue bilingue

La source outils/catalogue.py réutilise les textes du site. Ne pas mettre d’épreuve dans le dépôt. Prévoir Python, Playwright, Chromium et ImageMagick (convert). Depuis la racine, lancer python3 -m http.server 8081 --bind 127.0.0.1 puis, dans un second terminal, python3 outils/catalogue.py ../epreuves --epreuve. Les deux HTML et PDF de contrôle restent hors du site.

Pour régénérer les versions française et anglaise, lancer python3 outils/catalogue.py ../final sans option. Le catalogue présente les trois premières captures. Vérifier la couverture, les légendes, les sauts de page et la date de revue. Sur la branche de travail, remplacer les quatre fichiers catalogue-*.html et catalogue-*.pdf dans assets/ puis vérifier la clé catalogue avec fr et en pour les noms HTML, pdfFr et pdfEn pour les noms PDF. Les liens apparaissent sur la page Partenariats lorsque les quatre valeurs sont présentes.

## Limites

Les composants dynamiques nécessitent JavaScript. Les messages s’ouvrent dans la messagerie du visiteur et restent sous son contrôle. Vérifier les mentions légales avec un professionnel. Le visuel d’accueil présente des personnages fictifs. Ils ne représentent aucun membre de l’équipe.

## Version 3.0 — gestion des autorisations

Les pages ressources.html, ethique.html et actualites.html ont leur équivalent dans en/. Pour modifier une page, mettre à jour les deux versions. Les deux aperçus de l’accueil sont des copies optimisées des écrans réels accueil et readaptation. Conserver les originaux de la galerie.

### Ajouter une publication

Dans assets/contenus.js, mettre un objet par publication dans actualites. Indiquer date, fr, en, type et publie. Les types suggérés sont developpement, langues, campagne, evenement et partenariat. Ce dernier exige confirme:true. Pour une publication sponsorisée, renseigner sponsor avec le nom autorisé, puis préciser la nature du soutien et le programme dans les deux textes. Les publications les plus récentes vont en premier. La première actualité datée du 13 décembre est écrite directement dans les deux pages HTML.

### Ajouter un partenaire

Ne jamais déposer de logo ou de dossier dans le dépôt public avant d’avoir les droits de diffusion. Dans partenaires, ajouter un objet de ce format uniquement après validation.

```js
{
  nom: "Nom autorisé", periode: "AAAA – AAAA",
  fr: "Description", en: "Description",
  programme: {fr: "Programme financé", en: "Supported programme"},
  confirme: true, autorise: true,
  logo: "partenaires/nom.webp", logoAutorise: true
}
```

Sans confirmation et autorisation de publication, aucune carte ne s’affiche. Une autorisation distincte est exigée pour le logo. Contrôler les dates et retirer les éléments à expiration. Ne jamais utiliser ces options comme coffre-fort. Les sources, les branches et leur historique sont publics. Garder les contrats, le Media Kit confidentiel et les tarifs hors de GitHub.

### Présenter un indicateur

Dans observations ou projections, ajouter des objets avec fr et en (intitulé, valeur et unité), periode, source et methode. Ces deux derniers sont des objets bilingues de forme {fr:"…", en:"…"}. Pour les projections, methode précise les hypothèses. Indiquer verifie:true et publie:true uniquement après revue et accord. Pour une projection, la vérification porte sur la source et les hypothèses. Utiliser des agrégats anonymes. Aucune mesure automatique de visiteurs ni donnée de santé individuelle. Les objectifs restent dans objectifs.

### Documents

Les pièces publiques doivent avoir finalise:true et autorise:true, un chemin local dans assets et deux libellés. Tester le fichier sur la page Ressources dans les deux langues. Les deux catalogues déjà validés restent dans catalogue. Les pages HTML, les médias et les PDF du catalogue illustré correspondent à l’édition 2026. Toute réédition exige une nouvelle relecture avant diffusion.

### Hébergement

[Limites officielles de GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits). Le site présente le projet, ses ressources éducatives et ses possibilités de collaboration. Les boutons ouvrent le logiciel de messagerie ou WhatsApp. Aucun achat, contrat, paiement ou suivi commercial automatisé sur le site. Réexaminer l’hébergement avant toute évolution visant principalement des transactions, un commerce en ligne ou un service logiciel commercial. Faire valider juridiquement les collaborations avant leur mise en œuvre.
