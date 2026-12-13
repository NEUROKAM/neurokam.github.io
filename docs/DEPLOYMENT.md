# Validation et publication

1. Dans GitHub, ouvrir **Pull requests** et sélectionner la refonte. Lire **Files changed** et **Checks**. Les pages de la branche ne sont pas encore diffusées par GitHub Pages.
2. En local, lancer `python3 outils/controle.py` et `python3 outils/synchroniser.py --check` avec Python et Node.js installés. Pour les tests complémentaires voir TEST_REPORT.md.
3. Faire vérifier les affirmations, chiffres, contacts, consentements et supports publics par le promoteur. Attendre son accord explicite.
4. Après validation seulement, choisir **Merge pull request → Confirm merge**. Conserver la configuration Pages actuelle. Suivre **Actions → pages build and deployment** jusqu’au succès.
5. Ouvrir https://neurokam.github.io/ puis /en/ en navigation privée. Contrôler les menus, les deux PDF, les écrans, les courriels et le sitemap. Si nécessaire, ouvrir la demande fusionnée, choisir **Revert**, examiner puis valider la demande corrective.
6. Dans Google Search Console, cliquer sur **Ajouter une propriété → Préfixe de l’URL**, saisir https://neurokam.github.io/ puis **Continuer**. Choisir **Balise HTML**, copier la balise fournie dans le head de index.html via une nouvelle demande de fusion. Après publication choisir **Valider**, puis **Sitemaps**, saisir sitemap.xml et cliquer sur **Envoyer**. Aucun code de vérification n’a été inventé.

## Contrôler ce qui est vraiment publié

Dans **Settings → Pages**, vérifier **Deploy from a branch**, **main**, **/ (root)** et HTTPS. Ne rien modifier si ces réglages sont déjà présents. Après succès de la tâche Pages de la bonne révision, lancer `git fetch origin main` puis `python3 outils/publication.py origin/main` avec Python 3.9+, Git et curl. Le contrôle compare les octets de chaque page, des ressources, du sitemap et de robots.txt. Si un fichier diffère, il essaie une URL avec paramètre et signale les divergences, y compris les caches possibles. Une différence isolée ne justifie pas de republier. Vérifier aussi en navigation privée, contrôler l’URL exacte et comparer à nouveau après expiration du cache.

## Points de contrôle 3.1

Attendre l’accord du promoteur sur la biographie, le message et l’usage du portrait. Vérifier les deux éditions de promoteur.html, investisseurs.html, media-kit.html et presse.html, les fichiers à télécharger et les images de partage. Après la fusion autorisée, confirmer le succès de Pages sur le commit de fusion et relancer le comparateur. Vérifier à nouveau le portrait sur les pages et dans les documents si sa diffusion a été validée.
