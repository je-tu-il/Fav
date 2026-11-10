# ⭐ Gestionnaire & Nettoyeur de Favoris (Fav)

> **Outil d'analyse, d'audit et de restructuration de bibliothèques de favoris web** au format standardisé Netscape Bookmark HTML.

---

## 🎯 Fonctionnalités & Contenu

Ce dossier regroupe les exports et outils de traitement d'une volumineuse collection de marque-pages web :
- **Audit quantitatif instantané (`count_favs.py`)** : script Python analysant les balises HTML `<A HREF>` (liens) et `<H3>` (dossiers/catégories) pour évaluer le volume des favoris.
- **`favoris_14_10_2026.html`** : export brut original issu du navigateur (3 308 favoris répartis dans 212 dossiers).
- **`favoris_organises_14_10_2026.html`** : version réorganisée, nettoyée et dédoublée (3 184 favoris répartis dans 184 dossiers thématiques).

---

## 🏗️ Structure du Dossier

```
Fav/
├── count_favs.py                      # Script d'analyse et de comptage des favoris
├── favoris_14_10_2026.html            # Archive brute d'export navigateur (3 308 liens)
├── favoris_organises_14_10_2026.html  # Archive épurée et organisée (3 184 liens)
└── README.md                          # Documentation technique
```

---

## 🚀 Utilisation

```bash
# Analyser le premier fichier HTML présent dans le dossier
python count_favs.py

# Analyser un fichier spécifique
python count_favs.py favoris_organises_14_10_2026.html
```

---

## 🔍 Validation & Tests Effectués

| Fichier Analysé | Nombre de Favoris | Nombre de Dossiers | Statut |
|---|---|---|---|
| `favoris_14_10_2026.html` | 3 308 | 212 | Archive brute validée |
| `favoris_organises_14_10_2026.html` | 3 184 | 184 | Archive triée validée |

---

## 🤖 Guide de Reprise pour une IA

Si vous devez automatiser le traitement de ces favoris :
1. **Détecteur de Liens Morts (Dead Link Checker)** :
   - Écrire un script asynchrone (`httpx` / `aiohttp`) envoyant des requêtes `HEAD` pour signaler les URLs renvoyant un code 404, 410 ou un domaine expiré.
2. **Export JSON & SQLite** :
   - Parser l'arborescence des balises `<DL><DT><H3>` avec `BeautifulSoup4` pour générer un fichier `bookmarks.json` structuré avec date d'ajout (`ADD_DATE`) et hiérarchie de dossiers.
3. **Recherche Sémantique / Catégorisation par IA** :
   - Utiliser un modèle de langage pour classer automatiquement les liens sans dossier ou tagger chaque favori par thématique (Dev, Outils, Design, Finance, IA).
