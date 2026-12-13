# Gestion éditoriale 3.1

Suivre [le guide pas à pas](MAINTENANCE.md) pour éditer sur une branche. Ne jamais déposer de données privées dans le dépôt, même avec un statut masqué.

## Actualités

Copier la structure décrite dans MAINTENANCE.md. Indiquer une date réelle au format AAAA-MM-JJ, un auteur, un titre, un résumé, une catégorie et le contenu intégral dans les deux langues. Le contrôle masque les dates invalides ou futures, les traductions incomplètes et les partenariats non confirmés. Utiliser les codes ci-dessous dans type et traduire le libellé dans categorie.

| Code | Français | English |
|---|---|---|
| technologie | Développement technologique | Technology |
| langues | NEUROKAM Multilingue | Multilingual NEUROKAM |
| benevolat | Mobilisation bénévole | Volunteer outreach |
| equipe | Vie de l’équipe | Team news |
| recherche | Recherche | Research |
| terrain | Activités communautaires | Community activities |
| evenement | Événements | Events |
| partenariat | Partenariats confirmés | Confirmed partnerships |
| appel | Appels à collaboration | Calls for collaboration |

## Photographie et dossiers

Conserver l’original hors de GitHub. Après réception du fichier et autorisation, lancer depuis la racine `python3 outils/portrait.py /chemin/prive/photo.jpg`. Le script prévoit trois tailles proportionnelles sans agrandissement, avec orientation, suppression des métadonnées et conversion WebP. Contrôler le résultat avant envoi. Ne pas utiliser de génération d’image. Le lien professionnel optionnel est promoteur.linkedin dans assets/contenus.js.

Les textes des dossiers sont dans outils/dossiers.txt. Avec ReportLab, Pillow, ImageMagick, DejaVu Sans et Playwright installés, lancer dans l’ordre `python3 outils/dossiers.py`, `python3 outils/tailles.py`, `python3 outils/partage.py`, `python3 outils/versions.py`. Vérifier également les résumés HTML des pages media-kit et investisseurs et les traductions. Examiner chaque page exportée. Le kit presse ne contient que le texte public, le logo et le visuel institutionnel. Avant d’ajouter des photos ou des captures au ZIP, obtenir les droits de redistribution et contrôler les numéros d’urgence.

Pour le guide bénévole, renseigner guide dans assets/contenus.js avec le chemin relatif à assets et guideAutorise à true après accord. Ajouter aussi la fiche dans documents. Les liens vidéo et formulaire restent vides sans URL officielle. Toutes les modifications nécessitent une relecture et les contrôles de publication.
