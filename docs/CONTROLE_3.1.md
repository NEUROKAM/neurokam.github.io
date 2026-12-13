# Contrôle de NEUROKAM Website 3.1 · 13 décembre 2026

## Site public avant correction

La révision 342604b de main est celle du [déploiement réussi](https://github.com/NEUROKAM/neurokam.github.io/actions/runs/49116284369). GitHub Pages indique main à la racine, HTTPS imposé et état built. Les 105 fichiers publics correspondent octet pour octet à la révision, sans paramètre. Un second essai sur les pages index, prototype, actualites, promoteur et ressources dans chaque langue, avec et sans ?v=3.1, donne 20 correspondances sur 20. La réponse d’accueil autorise 600 secondes de cache. Aucun cache périmé reproduit depuis ce point d’accès. Cela ne permet pas de connaître l’état d’un autre appareil ou relais.

Les mentions de 3.0 sont présentes dans le contenu du site publié. Les deux pages Actualités présentent encore la précédente édition comme actuelle. Le script commun des rubriques Ressources et Partenariats indique aussi v3.0 pour les catalogues. Le numéro Android 2.0 est celui du prototype et reste correct.

## Changements proposés

- Rectification des deux actualités, régénération des deux catalogues HTML et PDF à partir des contenus actuels et correction des mentions de version et de taille. Repère 3.1 sur la page 404.
- Nettoyage des attributs vides, contrôle de l’uniformité des menus et pieds de page des 24 rubriques de chaque langue et vérification des mentions de version. Les deux catalogues autonomes conservent leur navigation de lecture et d’impression. La page 404 reste bilingue.
- Deux aperçus authentiques dès l’ouverture de Prototype, accès direct à la galerie de onze écrans, disponible en français et anglais. Les captures elles-mêmes proviennent de la bêta francophone. Actualisation des empreintes CSS et JS.
- Le portrait est absent des pages et des dossiers. Le fichier original n’est pas accessible dans les pièces disponibles. Aucun portrait de substitution. Le message est présent sous forme d’extrait sur les deux accueils et en cinq paragraphes sur chacune des deux pages dédiées.

## Contrôles effectués

Sur les versions publique et locale dans les deux langues, tests Chromium du menu, des 14 questions, de l’accès au profil, du changement de langue, des onze agrandissements avec précédent, suivant et fermeture, ainsi que des dix motifs de contact. Aucun message envoyé. Les quatre destinations externes de référence (OMS et politique GitHub) ont répondu HTTP 200. Le partage social et l’ouverture d’applications externes ne sont pas des essais de transmission réelle.

Les six PDF ont été ouverts avec extraction de texte (78 pages). Vérification visuelle des deux catalogues régénérés sur planches réduites. Téléchargements locaux des fiches Ressources, Media Kit, presse et investisseurs comparés aux fichiers source. Intégrité et liste autorisée des fichiers des deux archives ZIP contrôlées. Les documents Media Kit et investisseurs font chacun 12 pages par langue. Les kits presse contiennent les textes, le logo et le visuel. Les documents partenaires, jurys et presse publics sont identiques à ces fichiers.

Lighthouse mobile sur le domaine public, accueil FR avant fusion. Première mesure sous charge 49 en performance, puis 99 en exécution isolée avec LCP de 1,9 s. Accessibilité, bonnes pratiques et SEO à 100 sur les deux mesures. Le premier lancement de Chromium a refusé le certificat du relais réseau de l’environnement. Après validation TLS par curl, la clé publique du certificat de ce relais a été explicitement acceptée pour les tests Chromium uniquement. Aucun paramètre du site modifié. Ces chiffres de laboratoire varient avec l’environnement.

Contrôles locaux sur 51 HTML, balisage selon les règles du dépôt, JavaScript, parité des menus, liens internes, fichiers et fragments. Chromium à 320, 360, 390, 768, 1024, 1101 et 1440 px, clavier et axe sans anomalie détectée sur les règles testées. Inspection des rendus Prototype à 390 et 1440 px. Lighthouse mobile sur Prototype FR local a d’abord signalé une différence de proportions dans les images de la galerie. Correction CSS et dimensions intrinsèques, puis nouvelle vérification des deux pages Prototype sur sept largeurs, des onze proportions, du clavier et d’axe. Score final local 98 en performance, 100 en accessibilité, bonnes pratiques et SEO. Ces tests ne constituent pas une certification WCAG ou un essai sur appareil physique.

## Après autorisation

Fusionner uniquement après validation. Attendre le succès de Pages sur le commit de fusion. Relancer outils/publication.py sur origin/main, vérifier les mentions du catalogue, les deux pages Actualités, le lien direct de la galerie et les documents dans chaque langue. Aucun résultat sur le futur déploiement n’est présumé.
