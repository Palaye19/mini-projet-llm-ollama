# Mini-projet LLM & Ollama — Assistant conversationnel intelligent

Assistant conversationnel développé en Python, utilisant un modèle de langage
(LLM) exécuté **localement** via [Ollama](https://ollama.com), avec une
interface utilisateur [Streamlit](https://streamlit.io).

## Fonctionnalités

- Envoi de messages à un LLM local et affichage de la réponse en streaming.
- Historique complet de la conversation (affiché et exportable en `.txt`).
- Réinitialisation de la conversation en un clic.
- Sélection du modèle LLM à utiliser (parmi ceux installés dans Ollama).
- Prompt système modifiable pour configurer le comportement de l'assistant.
- Réglage de la température (créativité des réponses).
- Gestion des erreurs de communication avec Ollama (serveur arrêté, modèle
  manquant, timeout...).

## Architecture du projet

```
mini-projet-llm-ollama/
├── app.py              # Interface Streamlit (point d'entrée)
├── llm.py              # Communication HTTP avec l'API Ollama
├── config.py           # Configuration (URL Ollama, modèle par défaut, prompt système...)
├── requirements.txt    # Dépendances Python
├── utils/
│   └── history.py      # Gestion de l'historique de conversation
└── screenshots/        # Captures d'écran de l'application
```

## Prérequis

- Python 3.10+
- [Ollama](https://ollama.com/download) installé sur la machine

## Installation

1. **Installer Ollama** (voir https://ollama.com/download) puis démarrer le serveur :

   ```powershell
   ollama serve
   ```

2. **Télécharger un modèle** (exemple avec Llama 3.2) :

   ```powershell
   ollama pull llama3.2
   ```

3. **Créer un environnement virtuel et installer les dépendances Python** :

   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

## Exécution

```powershell
streamlit run app.py
```

L'application s'ouvre automatiquement dans le navigateur à l'adresse
`http://localhost:8501`.

## Modèle LLM utilisé

| Caractéristique | Valeur |
|---|---|
| Nom | `llama3.2:latest` |
| Éditeur | Meta |
| Famille | Llama |
| Taille | 3.2B paramètres |
| Quantification | Q4_K_M |
| Taille sur disque | ~2.0 Go |
| Fenêtre de contexte | 131 072 tokens |
| Capacités | completion, tool calling |

**Points forts observés** : réponses rapides (modèle de taille modeste, adapté
à un usage local sans GPU dédié), bonne compréhension du français, cohérent
sur des échanges multi-tours grâce à sa grande fenêtre de contexte.

**Limites observées** : comme tout modèle de cette taille, moins précis que
les modèles plus grands (GPT-4, Llama 70B...) sur des tâches de raisonnement
complexe ou des connaissances très pointues.

Tests réalisés en ligne de commande avec `ollama run llama3.2`, puis via
l'application Streamlit (voir capture ci-dessous).

## Captures d'écran

![Interface de l'application](screenshots/interface.png)

*L'assistant connecté à Ollama (modèle `llama3.2:latest`), répondant à une
question en streaming.*

## Configuration

Les variables d'environnement suivantes permettent de surcharger la config
par défaut (`config.py`) :

| Variable | Description | Défaut |
|---|---|---|
| `OLLAMA_BASE_URL` | URL du serveur Ollama | `http://localhost:11434` |
| `OLLAMA_DEFAULT_MODEL` | Modèle par défaut | `llama3.2` |

## Auteur

Projet réalisé dans le cadre du mini-projet "LLM et Ollama".
