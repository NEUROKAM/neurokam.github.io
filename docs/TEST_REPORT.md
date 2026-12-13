# Rapport de tests du 13 décembre 2026

Tests locaux sur serveur HTTP, hors production. Les contrôles automatiques ne certifient ni conformité WCAG complète, ni exactitude clinique, ni conformité juridique.

| Contrôle | Résultat |
|---|---|
| Python, Node et HTML | 47 HTML dont 404 et deux catalogues, 46 URL canoniques dans le sitemap, titres uniques, alternances, liens internes, fragments, ressources statiques, tailles et syntaxe JS vérifiés. html-validate 9 sans erreur sur les règles du dépôt. |
| Chromium et Playwright | 47 pages à 320, 360, 390, 768, 1024, 1101 et 1440 px. Aucun débordement horizontal détecté. Aucun échec de ressource chargée ou erreur JS relevé. |
| Accessibilité | axe-core 4.10.3, balises wcag2a, wcag2aa, wcag21aa et wcag22aa à 1440 px, aucune violation détectée. Menu ouvert par Entrée et fermé par Échap à 360 px. Galerie testée au clavier. |
| Sans JavaScript et texte agrandi | Accueil, partenariats, contact, prototype, programmes, impact et ressources FR à 360 px. Vérification du titre, des coordonnées et de la largeur dans les deux modes. Menu accessible sans scripts. |
| Fonctionnel | 11 images décodées par langue, ouverture, flèche droite et Échap. Téléchargements FR/EN, bascule des catalogues et 15 pages par PDF. Fichiers réduits à environ 1,5 Mo chacun. Vérification des sujets de courriel, sans envoi réel. |
| Publication conditionnelle | Tests locaux en mémoire des filtres de confirmation et autorisation des partenaires, actualités, observations, projections et documents. Aucun enregistrement de test publié. |
| Réseau limité | Accueil FR sous Chromium à 500 kbit/s, latence simulée 300 ms. Navigation mesurée à 5,68 s, environ 299 ko de ressources au relevé. |
| Lighthouse mobile 12.8.2 | Accueil FR local uniquement. Premier essai sous charge 66 en performance, puis 84. Après correction du décalage du menu, dernier essai 92 en performance, 100 en accessibilité, 100 en bonnes pratiques et 100 en SEO. CLS final 0. Les valeurs varient selon la machine. |
| Sécurité | Revue du code et des schémas de liens, recherche de motifs de clés et mots de passe sans correspondance. Aucune dépendance réseau de suivi. Workflow limité à la lecture du contenu. Paramètres administratifs Actions inaccessibles au connecteur, aucune modification de droits. |

## Rejouer

Lancer les commandes de DEPLOYMENT.md. Dans un terminal, démarrer le serveur du README. Avec Playwright Python et Chromium installés, lancer dans un autre terminal `python3 outils/navigateur.py /chemin/vers/axe.min.js`. Utiliser une copie locale d’axe-core. Pour le balisage, exécuter `html-validate *.html en/*.html assets/*.html` avec la configuration du dépôt. Les outils de test ne sont pas chargés par les visiteurs.

## Limites

Aucun essai sous lecteur d’écran humain, Safari iOS, téléphone physique ou réseau mobile réel. La couverture ne comprend pas toutes les combinaisons de boutons, navigateurs et réglages. Aucun envoi de message, test clinique ou audit exhaustif des destinations externes. Refaire les mesures sur le domaine après validation et publication. Les en-têtes HTTP, journaux et protections du serveur relèvent de GitHub Pages.

## Contre-vérification après la publication nº 5

Le 13 décembre 2026, la source Pages confirmée par API est main à la racine, HTTPS imposé. La demande nº 5 issue de feature/neurokam-website-3.0 est fusionnée dans 13566bc. Le déploiement 49110542268 a réussi. Deux comparaisons du domaine public ont retrouvé les 79 fichiers de cette révision sans paramètre. Le serveur indique une durée de cache de 600 secondes. Cela ne permet pas de déterminer ce qui a été affiché sur l’appareil du visiteur.

Corrections de la branche correctifs/publication-3, vérifiées localement avant fusion

- Repère Site officiel 3.0 distinct d’Android 2.0, rubrique des nouveautés bilingue, URL de styles et scripts liées à leur contenu et contrôle automatisé. Suppression d’une deuxième demande de démonstration redondante, accès de secours au catalogue et au bénévolat sans scripts, vérification bilingue de la catégorie des partenaires.
- 47 pages contrôlées, HTML, JavaScript, synchronisation, liens et versions valides. Chromium à sept largeurs de 320 à 1440 px, clavier et axe sur les 47 pages sans erreur détectée. Captures des deux accueils à cinq largeurs, inspection visuelle sur mobile et ordinateur. Vérification des liens des nouveautés, des cinq programmes, du tableau, des dix motifs de courriel, des onze captures, de la navigation dans la galerie et des deux PDF.
- Lighthouse mobile local, accueil français du correctif. Performance 76 pendant le parcours automatisé puis 91 en exécution isolée, LCP 2,3 secondes. Accessibilité, bonnes pratiques et SEO à 100 pour les deux essais. Aucun score de production déduit.

Les limites et ressources en attente décrites dans ASSETS_REQUIRED.md restent applicables. Les contrôles ne valident ni la réglementation, ni les données du pilote, ni les fonctions médicales de l’application.

## Version 3.1 · 13 décembre 2026

- Comparaison avant modification de 79 ressources distantes avec main à la révision 6e8cfa2. Toutes identiques. Les mesures suivantes portent sur la branche locale.
- 51 pages HTML, 50 URL de sitemap, syntaxe JavaScript, liens et fragments, parité des menus, URL de partage, titres, traductions liées, validité des archives ZIP, en-têtes PDF et tailles. Vérifications HTML selon .htmlvalidate.json, synchronisation de la frise et empreintes des ressources.
- Chromium sur 320, 360, 390, 768, 1024, 1101 et 1440 px, 51 pages sans débordement détecté, aucune erreur JS bloquante. Menu et galerie au clavier. Axe à 1440 px selon les balises documentées plus haut. Un contraste insuffisant du lien vers le promoteur sur Équipe a été corrigé. Nouvelle passe sans violation signalée.
- Parcours supplémentaires sur neuf rubriques par langue. Texte porté à 32 px à 390 px de large, FAQ au clavier, message en cinq paragraphes, dix jalons, bénévolat par courriel, téléchargement et comparaison binaire des fichiers proposés. Vérification des règles de publication sur données de test exclusivement en mémoire, des URL et des courriels.
- Contrôle visuel des 16 aperçus, des écrans mobiles et des 48 pages des nouveaux PDF en planches réduites. Extraction de texte sur les 78 pages des six PDF. Chaque nouveau PDF fait 12 pages et environ 1,2 Mo. Les deux archives presse contiennent uniquement le logo, le visuel de partage et les textes publics.
- Lighthouse 12.8.2, accueil FR local mobile, dernière mesure isolée de cette édition sans photo. Performance 92, accessibilité 100, bonnes pratiques 100 et SEO 100. LCP 2,5 s.
- Revue des fichiers publics, recherche de motifs de secrets et vérification de liens HTTPS. Pas de secret détecté par ces contrôles. Aucun nouveau script externe exécuté chez le visiteur. Les liens de partage sont ouverts à la demande. Pas de certification clinique, juridique, de sécurité ou WCAG. Aucun test du portrait réel, d’appareil mobile physique, de lecteur d’écran humain ou du déploiement 3.1.
