# UIYA ALUMNI – Projet front-end (HTML, CSS, JavaScript)

## Lancer le site
1. Ouvrir le dossier `uiya-alumni-vscode` dans VS Code.
2. Installer l'extension « Live Server » (si besoin), puis clic droit sur `index.html` > « Open with Live Server ».

## Comptes de démonstration
| Rôle | Nom | Prénom | Email | Mot de passe |
|---|---|---|---|---|
| Administrateur | Administrateur | UIYA | admin@uiya.demo | Admin2026! |
| Ancien étudiant | Démo | Ancien | ancien@uiya.demo | Ancien2026! |

## Structure
- `index.html` : toute la page (Accueil, À propos, Promotions, Annuaire, Services, Actualités, Espace personnel, Administration, Contact, footer, fenêtre de connexion)
- `css/style.css` : styles (couleurs en haut du fichier, variables `--vert` et `--citron`)
- `js/menu.js` : menu latéral (liste `MENU`, rôles, mode sombre, recherche)
- `js/page.js` : animations (apparition, compteurs)
- `js/app.js` : connexion, comptes, accès protégé, annuaire, administration, sauvegarde
- `assets/images/` : photos

## Important
Les comptes sont enregistrés dans le navigateur (localStorage) : c'est une SIMULATION pour la démonstration.
Une vraie sécurité demande un serveur (PHP + MySQL, mots de passe hachés, contrôle d'accès côté serveur).
Pour tout remettre à zéro : outils du navigateur > Application > Stockage local > effacer.
