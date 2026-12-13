# NEUROKAM 3.1 · Rapport au promoteur

La branche part de 6e8cfa2, version 3.0 déployée. Les 79 fichiers publics contrôlés correspondaient à main. La mise à jour conserve les anciennes URL et le prototype 2.0. Le site passe de 47 à 51 pages HTML.

| Travaux | Statut | Détail |
|---|---|---|
| Audit, contrôle de Pages et inventaire | Réalisée et testée | Comparaison avant travaux et vérification du site bilingue existant. |
| Profil et mot du promoteur | Réalisée et testée | promoteur.html et en/promoteur.html, biographie, vision, message fourni, signature typographique et contact. Le CHU est une affiliation professionnelle uniquement. Validation éditoriale attendue. |
| Portrait | Bloquée | L’image intégrée au message ne fournit pas de fichier original accessible. Aucun visage généré. Conversion proportionnelle et intégration préparées dans outils/portrait.py, à tester avec le fichier. Les supports utilisent le logo en attendant. |
| Accueil, équipe et bénévolat | Réalisée et testée | Accueil réorganisé, profils liés, sept résidents présentés collectivement, 14 questions et réponses par langue, participation et perspective multilingue élargie. |
| Prototype et vidéo | Partiellement réalisée | 11 captures réelles de la bêta et galerie conservées. Scénario bilingue de 150 secondes rédigé. Vidéo non fournie. |
| Partenariats, modèle et jurys | Réalisée et testée | Deux nouvelles pages investisseurs.html, modèle B2B2C, parcours de collaboration et quatre niveaux conservés. Deux Media Kits et deux présentations publiques de 12 pages chacun, en français et en anglais. |
| Ressources, presse, actualités, impact | Réalisée et testée | Deux archives presse, documents consultables et téléchargeables, contrôle des dates et traductions, dix étapes sans résultats inventés. |
| Navigation, partage, accessibilité et SEO | Réalisée et testée | Navigation et pied de page harmonisés sur les 48 pages principales, correction du contraste sur Équipe, 16 visuels de partage, sitemap et données structurées. |
| Documentation et administration | Réalisée | Guides de maintenance, de publication, de partage, de gestion et scénario vidéo. |
| Services et ressources conditionnels | Préparée pour activation future | Profils autorisés, LinkedIn, guide, formulaire, vidéo, indicateurs, comptes sociaux et mesure locale désactivée. |
| Publication 3.1 | Bloquée | Attendre l’accord du promoteur avant fusion. |

Les ressources utilisées proviennent du logo officiel, des illustrations et captures existantes de la bêta Android, du catalogue, des textes du promoteur et du cahier des charges. Aucun tarif, revenu, partenaire ou résultat clinique fictif. Le portrait et les ressources en attente sont détaillés dans docs/ASSETS_REQUIRED.md.

Les tests locaux sont consignés dans docs/TEST_REPORT.md. Les 51 pages ont été contrôlées sur sept largeurs. Lighthouse mobile sur l’accueil français local a mesuré 92 en performance et 100 en accessibilité, bonnes pratiques et SEO. Ces mesures ne constituent pas une certification.

Avant fusion, valider la biographie, le mot, les supports et le portrait. Après accord, fusionner dans main, attendre la tâche GitHub Pages et comparer les fichiers publics à la révision de fusion selon docs/DEPLOYMENT.md. Vérifier les téléchargements et les deux langues sur le domaine.
# Rapport au promoteur · NEUROKAM Website 3.0

## Réalisée et testée

- Audit de la base 715174e et conservation des anciennes URL. Passage de 33 à 47 pages HTML.
- Création dans chaque langue de programmes, prevention, education, readaptation, inclusion, media-kit et presse. Langues constitue le cinquième programme.
- Mise à jour dans les deux langues de l’accueil, du projet, du prototype, des langues, de la science, de l’équipe, de l’impact, des partenariats, des ressources, des actualités, du contact, de la charte, des mentions, de la confidentialité et de l’avertissement. Mise à jour de la page 404.
- Logo original drawable/neurokam_logo_v3 et onze captures de la version Android fournie, bf.neurokam.app 2.0.0-beta.1-test-optimisee, code 24. Illustrations tirées de la bêta. Catalogues web et PDF régénérés à partir du générateur existant. Barre de test masquée à l’affichage.
- Statuts des fonctionnalités, frise, objectifs provisoires, étapes de traduction, partenariat fondateur, comparatif, modèle de durabilité, exemples de visibilité, courriels, SEO, données structurées et navigation mobile. Correction du décalage au chargement, des titres identiques et du balisage incomplet. Voir [tests](docs/TEST_REPORT.md).

## Réalisée

- Documentation de maintenance, circuit éthique, procédure de publication et modèle technique du tableau de bord. Voir [guide](docs/MAINTENANCE.md) et [partenariats](docs/PARTNERSHIP_GUIDELINES.md).

## Partiellement réalisée

- Accessibilité et performance contrôlées en laboratoire. Revue juridique, tests assistés avec des utilisateurs et vérification sur le domaine après déploiement à prévoir. Les documents disponibles ont été conservés. La bibliothèque attend les autres pièces validées.

## Préparée pour activation future

- Intégration des profils et logos autorisés, actualités, publications, indicateurs, formulaire, réseaux, WhatsApp, démonstration et liens de diffusion. Mesure d’audience inactive. Tableau privé limité à sa conception.

## Bloquée en attente de validation

- Diffusion de ressources non reçues, confirmation des objectifs et des coordonnées de secours, activation Search Console et publication dans main. Voir [éléments à fournir](docs/ASSETS_REQUIRED.md) et [publication](docs/DEPLOYMENT.md).
