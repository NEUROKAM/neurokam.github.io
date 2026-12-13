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
