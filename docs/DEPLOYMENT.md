# Validation et publication

1. Dans GitHub, ouvrir **Pull requests** et sélectionner la refonte. Lire **Files changed** et **Checks**. Les pages de la branche ne sont pas encore diffusées par GitHub Pages.
2. En local, lancer `python3 outils/controle.py` et `python3 outils/synchroniser.py --check` avec Python et Node.js installés. Pour les tests complémentaires voir TEST_REPORT.md.
3. Faire vérifier les affirmations, chiffres, contacts, consentements et supports publics par le promoteur. Attendre son accord explicite.
4. Après validation seulement, choisir **Merge pull request → Confirm merge**. Conserver la configuration Pages actuelle. Suivre **Actions → pages build and deployment** jusqu’au succès.
5. Ouvrir https://neurokam.github.io/ puis /en/ en navigation privée. Contrôler les menus, les deux PDF, les écrans, les courriels et le sitemap. Si nécessaire, ouvrir la demande fusionnée, choisir **Revert**, examiner puis valider la demande corrective.
6. Dans Google Search Console, cliquer sur **Ajouter une propriété → Préfixe de l’URL**, saisir https://neurokam.github.io/ puis **Continuer**. Choisir **Balise HTML**, copier la balise fournie dans le head de index.html via une nouvelle demande de fusion. Après publication choisir **Valider**, puis **Sitemaps**, saisir sitemap.xml et cliquer sur **Envoyer**. Aucun code de vérification n’a été inventé.
