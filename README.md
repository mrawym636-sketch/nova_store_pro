# 🚀 NOVA STORE Pro

Une application de gestion de point de vente / back‑office (prototype) conçue avec CustomTkinter. Interface sombre « cyber/dark », tableau de bord, gestion de stock/clients/fournisseurs, panier & ventes, export CSV des données.

Résumé rapide : une application desktop légère pour piloter un magasin - gestion des produits, clients, fournisseurs, ventes et export des rapports.

## Fonctionnalités principales
- Tableau de bord (KPIs, synthèse rapide)
- Analytics (compteurs rapides)
- Gestion complète du Stock (CRUD : Ajouter / Modifier / Supprimer / Actualiser)
- Gestion des Clients (CRUD)
- Gestion des Fournisseurs (CRUD)
- Module Ventes : sélection produits, panier, modification quantité (+/−), suppression, validation (décrémente le stock)
- Rapports : export CSV (Produits / Clients / Fournisseurs)
- Thème dark soigné (CustomTkinter)
- Données d'exemple intégrées pour démarrer immédiatement

## Prérequis
- Python 3.8+
- Package Python :
  - customtkinter (interface moderne)
- Bibliothèques standard utilisées : tkinter (ttk, messagebox, filedialog), csv, json, datetime

Installation des dépendances :
```bash
python -m pip install --upgrade pip
pip install customtkinter
```

(Remarque : selon votre plateforme, `tkinter` peut déjà être inclus dans l'installation de Python. Sur certaines distributions Linux vous devrez installer le paquet système, ex. `sudo apt install python3-tk`.)

## Lancer l'application
Depuis le dossier contenant `nova_store_pro.py` :

```bash
python nova_store_pro.py
```

L'interface s'ouvrira : la barre latérale donne accès aux pages (Dashboard, Analytics, Stock, Ventes, Clients, Fournisseurs, Rapports).

## Structure & comportements importants
- L'application est single‑file : tout est implémenté dans `nova_store_pro.py`.
- Données d'exemple chargées à l'initialisation (listes `self.products`, `self.clients`, `self.fournisseurs`).
- Les modifications (CRUD, ventes) s'appliquent en mémoire seulement pendant l'exécution (aucune base de données ni persistance automatique).
- Export CSV : via l'UI → page Rapports → bouton "Exporter CSV" (ouvre un dialogue pour choisir le fichier).
- Validation d'une vente : décrémente le stock des produits vendus, incrémente un compteur de vente interne (format facture NV-YYYYMMDD-####).

## Limitations / Points à améliorer
- Persistance : actuellement aucune sauvegarde automatique. Ajoutez une sérialisation (JSON / SQLite) pour persister les produits, clients et fournisseurs entre sessions.
- Concurrence / multi‑utilisateur : ce prototype est mono‑utilisateur (desktop). Pour usage multi‑poste, migrer vers un back‑end (API + DB).
- Validation & sécurité : validation basique des champs ; ajouter contrôles plus stricts (formats email, plage de prix, gestion d'erreurs plus détaillée).
- Internationalisation : textes en français actuellement — factoriser pour i18n si nécessaire.
- Tests automatisés : aucun test fourni (unitaires / UI).
- Package & distribution : envisager PyInstaller / Briefcase pour produire un exécutable multiplateforme.

## Suggestions d'améliorations rapides (exemples)
- Sauvegarde automatique / bouton « Enregistrer » → dump JSON :
  - `products.json`, `clients.json`, `fournisseurs.json`
- Remplacer listes en mémoire par SQLite (module `sqlite3`) et ajouter migrations simples.
- Ajouter authentification utilisateur + rôles (utilisateur, caissier, admin).
- Ajouter export PDF (factures) en plus du CSV (ex. ReportLab, WeasyPrint).
- Ajouter recherche / filtre sur les tables (Treeview) et pagination si dataset volumineux.

## Exemple : sauvegarder les produits en JSON (snippet)
Voici un petit snippet à intégrer si vous voulez enregistrer/charger les produits au démarrage :
```python
# Sauvegarder
with open('products.json','w', encoding='utf-8') as f:
    json.dump(self.products, f, ensure_ascii=False, indent=2)

# Charger (au démarrage)
try:
    with open('products.json','r', encoding='utf-8') as f:
        self.products = json.load(f)
except FileNotFoundError:
    pass  # garder les produits d'exemple
```

## Personnalisation de l'UI
- Couleurs et polices au début du fichier (`self.colors`) : modifiez pour adapter la charte.
- CustomTkinter fournit des thèmes clairs/sombres via `ctk.set_appearance_mode("Dark")` / `"Light"`.
- Le style des Treeview est stylé via `ttk.Style()` dans `style_treeview()` — adaptez pour uniformiser les tableaux.

## Contribution
- Forkez, développez sur une branche, ouvrez une Pull Request.
- Suggestions : ajouter persistance SQLite, tests unitaires, packaging (PyInstaller) et corrections UX.

## Licence
Aucune licence incluse par défaut — ajoutez un fichier `LICENSE` (ex. MIT) si vous souhaitez rendre le projet réutilisable publiquement.

---

Si vous voulez, je peux :
- Générer un README.md en anglais ou bilingue FR/EN.
- Ajouter des exemples `products.json` / `clients.json` et intégrer le chargement/sauvegarde automatique.
- Créer un petit script `requirements.txt` et un guide pour créer un exécutable avec PyInstaller.
Dites-moi ce que vous préférez et je l'ajoute.
