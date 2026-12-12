"""Configuration centrale de l'application (URL Ollama, modèle par défaut, prompt système)."""

import os

# URL du serveur Ollama (API HTTP locale)
OLLAMA_BASE_URL = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434")

# Modèle utilisé par défaut si aucun n'est sélectionné / détecté
DEFAULT_MODEL = os.environ.get("OLLAMA_DEFAULT_MODEL", "llama3.2")

# Liste de secours affichée si Ollama ne répond pas (ex: pour pré-remplir l'UI)
FALLBACK_MODELS = ["llama3.2", "mistral", "gemma2"]

# Prompt système par défaut : définit le comportement de l'assistant
DEFAULT_SYSTEM_PROMPT = (
    "Tu es un assistant conversationnel utile, clair et concis. "
    "Réponds en français sauf si l'utilisateur écrit dans une autre langue."
)

# Température par défaut (créativité des réponses)
DEFAULT_TEMPERATURE = 0.7

# Timeout (secondes) pour les requêtes HTTP vers Ollama
REQUEST_TIMEOUT = 120
