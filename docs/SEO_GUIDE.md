# Référencement et partage

1. Vérifier les titres, descriptions, URL canoniques, langues alternées et aperçus sur chaque paire. Pour le promoteur, conserver ProfilePage avec Person. Ne pas attribuer de partenariat au CHU.
2. Régénérer les 16 images sociales de 1200 × 630 avec `python3 outils/partage.py` (Playwright et Chromium). Vérifier le texte et le cadrage. Les liens de partage ne contactent les plateformes qu’après clic.
3. Exécuter les contrôles indiqués dans DEPLOYMENT.md. Après fusion, utiliser dans Search Console la propriété préfixe https://neurokam.github.io/ et le sitemap sitemap.xml. Les clics de validation sont détaillés au point 6 de DEPLOYMENT.md. Seul le titulaire peut fournir la balise de vérification.
4. Inspecter les URL du profil et des présentations dans les deux langues. Demander une indexation après publication. Le délai et le classement dépendent du moteur.

## Mesure facultative

Search Console permet de consulter gratuitement les clics provenant de Google après vérification, sans ajouter de script aux pages. Cela ne mesure pas toutes les visites. Une instance privée de Matomo libre pourrait recevoir des événements agrégés si un hébergement autorisé est disponible. Prévoir une étude des coûts d’exploitation, du consentement et des durées de conservation avant activation. Les événements locaux incluent la langue fr ou en. Aucune transmission analytique n’est active.
