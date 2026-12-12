# Guide complet du projet — Ce qui a été fait, étape par étape

Ce document récapitule **tout** ce qui a été réalisé pour ce mini-projet,
dans l'ordre chronologique, avec chaque commande expliquée. Il te sert de
mémo si tu dois refaire la manip sur une autre machine, ou si l'enseignant
te demande d'expliquer ta démarche.

> Ce fichier est un mémo personnel, il n'est pas nécessaire de le pousser
> sur GitHub (mais tu peux si tu veux).

---

## 1. Ce qu'on devait construire

Un assistant conversationnel qui tourne **entièrement en local** :
- Un modèle de langage (LLM) exécuté par **Ollama** sur ta machine (pas d'API payante, pas de cloud).
- Une application **Python** qui dialogue avec ce modèle via une API HTTP.
- Une interface graphique avec **Streamlit** (chat, historique, choix du modèle...).
- Le tout versionné et livré via un **dépôt GitHub public**.

---

## 2. Logiciels à installer au préalable

| Logiciel | Pourquoi | Lien |
|---|---|---|
| **Python 3.10+** | Pour exécuter l'application et Streamlit | https://www.python.org/downloads/ |
| **Ollama** | Serveur qui fait tourner le LLM en local | https://ollama.com/download |
| **Git** | Pour versionner et pousser le code sur GitHub | https://git-scm.com/downloads |
| **Un compte GitHub** | Pour héberger le dépôt public demandé | https://github.com |

Sur ta machine, Python, Git et le GitHub CLI (`gh`) étaient déjà installés.
Seul **Ollama** a dû être installé manuellement (le `.exe` téléchargé depuis
le site officiel), car l'installation automatique via `winget` a été
interrompue — tu l'as fait toi-même, ce qui est très bien.

---

## 3. Étape 1 — Écriture du code de l'application

Fichiers créés dans le dossier du projet :

```
mini-projet-llm-ollama/
|-- app.py              # Interface Streamlit (point d'entrée de l'appli)
|-- llm.py              # Communication HTTP avec l'API Ollama (/api/tags, /api/chat)
|-- config.py           # Config centrale (URL d'Ollama, modèle par défaut, prompt système)
|-- requirements.txt    # Dépendances Python (streamlit, requests)
|-- .gitignore          # Fichiers à ne jamais versionner (__pycache__, .venv, .env...)
|-- README.md           # Documentation officielle du projet (pour GitHub)
|-- utils/
|   |-- __init__.py
|   `-- history.py      # Classe ConversationHistory : stocke les échanges user/assistant
`-- screenshots/
    `-- interface.png    # Capture d'écran de l'appli en fonctionnement
```

**Rôle de chaque fichier technique :**

- **`config.py`** : regroupe toutes les constantes modifiables (URL d'Ollama
  `http://localhost:11434`, nom du modèle par défaut, prompt système par
  défaut, température par défaut). Ça évite de modifier le code partout si
  on change une valeur.

- **`llm.py`** : contient les fonctions qui parlent à Ollama en HTTP :
  - `is_server_running()` : vérifie qu'Ollama répond.
  - `list_models()` : récupère la liste des modèles installés (`GET /api/tags`).
  - `chat_stream()` : envoie la conversation et reçoit la réponse **en streaming**
    (`POST /api/chat`), avec gestion des erreurs (serveur éteint, modèle
    manquant, timeout).

- **`utils/history.py`** : classe `ConversationHistory` qui garde la liste des
  messages (rôle + contenu + horodatage), sait la réinitialiser, la
  convertir au format attendu par Ollama, et l'exporter en texte brut.

- **`app.py`** : assemble tout avec Streamlit — barre latérale (modèle,
  température, prompt système, bouton réinitialiser, export .txt,
  historique brut) et zone de chat principale (`st.chat_message`,
  `st.chat_input`).

---

## 4. Étape 2 — Installer et démarrer Ollama

```powershell
ollama --version
```
> Vérifie que l'installation a réussi et affiche la version.

```powershell
ollama pull llama3.2
```
> Télécharge le modèle **llama3.2** (3.2 milliards de paramètres, ~2 Go)
> depuis la bibliothèque de modèles d'Ollama vers ta machine.

```powershell
ollama run llama3.2
```
> Lance une conversation en ligne de commande avec le modèle, pour vérifier
> qu'il répond correctement (demandé dans la Partie 1 du cahier des
> charges). Tape `/bye` pour quitter.

**Remarque rencontrée** : juste après l'installation, la commande `ollama`
n'était pas reconnue dans le terminal déjà ouvert. C'est normal : Windows ne
recharge le `PATH` (la liste des dossiers où chercher les programmes) que
dans les **nouveaux** terminaux. Il a suffi de fermer/rouvrir le CMD.

Ollama tourne ensuite **en arrière-plan automatiquement** (icône dans la
barre des tâches), il n'y a pas besoin de laisser un terminal ouvert avec
`ollama serve`.

---

## 5. Étape 3 — Installer les dépendances Python

```powershell
cd "C:\Users\hp\Documents\mini-projet-llm-ollama"
```
> Se place dans le dossier du projet.

```powershell
pip install -r requirements.txt
```
> Installe les librairies Python nécessaires listées dans `requirements.txt` :
> - `streamlit` : le framework d'interface graphique.
> - `requests` : pour faire les appels HTTP vers Ollama.

---

## 6. Étape 4 — Lancer l'application

```powershell
python -m streamlit run app.py
```
> Démarre le serveur Streamlit et ouvre l'application dans le navigateur à
> l'adresse `http://localhost:8501`.

**Remarque rencontrée** : la commande `streamlit run app.py` seule ne
fonctionnait pas (« n'est pas reconnu »), car l'exécutable `streamlit.exe`
n'était pas non plus dans le `PATH`. La forme `python -m streamlit run app.py`
contourne le problème en demandant directement à Python de charger et
d'exécuter le module `streamlit`, sans dépendre du `PATH`.

Une fois lancée, l'application a été testée avec une vraie question
(« Qu'est-ce qu'un LLM ? ») : le modèle `llama3.2:latest` a répondu
correctement, en streaming, confirmant que toute la chaîne fonctionne
(Streamlit -> `llm.py` -> API Ollama -> modèle -> réponse affichée).

---

## 7. Étape 5 — Documentation (README.md)

Le `README.md` a été complété avec les vraies informations du modèle
récupérées via l'API d'Ollama (`GET /api/tags`) :

| Caractéristique | Valeur |
|---|---|
| Nom | `llama3.2:latest` |
| Éditeur | Meta |
| Taille | 3.2B paramètres, quantification Q4_K_M, ~2.0 Go sur disque |
| Contexte | 131 072 tokens |

Une capture d'écran réelle de l'application (sidebar + conversation) a été
ajoutée dans `screenshots/interface.png`.

---

## 8. Étape 6 — Versionnement et envoi sur GitHub

```powershell
git init -b main
```
> Transforme le dossier en dépôt Git, avec `main` comme branche par défaut.

```powershell
git add -A
```
> Ajoute tous les fichiers du projet à la zone de "staging" (prêts à être
> commités), à l'exception de ceux listés dans `.gitignore`.

```powershell
git commit -m "Assistant conversationnel LLM local via Ollama et Streamlit"
```
> Crée le premier instantané (commit) de l'historique du projet.

```powershell
git remote add origin https://github.com/Palaye19/mini-projet-llm-ollama.git
```
> Déclare l'adresse du dépôt GitHub distant sous le nom `origin`.

```powershell
git push -u origin main
```
> Envoie (pousse) le commit local vers GitHub, et lie désormais la branche
> locale `main` à `origin/main` (les prochains `git push` n'auront plus
> besoin de préciser `-u origin main`).

**Vérification finale** : le contenu du dépôt distant a été relu via l'API
GitHub pour confirmer que les 10 fichiers étaient bien présents, le dépôt
public, et la branche par défaut `main`.

---

## 9. Pour aller plus loin (si tu veux faire des modifications)

Après avoir modifié du code localement :

```powershell
git add -A
```
```powershell
git commit -m "Description de ta modification"
```
```powershell
git push
```

Pour relancer l'application après une modification de `app.py` :
Streamlit recharge automatiquement la page si le serveur est encore lancé
(watcher de fichiers). Sinon :

```powershell
python -m streamlit run app.py
```

---

## 10. Résumé express (si tu dois tout refaire sur une autre machine)

```powershell
ollama pull llama3.2
```
```powershell
cd "chemin\vers\mini-projet-llm-ollama"
```
```powershell
pip install -r requirements.txt
```
```powershell
python -m streamlit run app.py
```
