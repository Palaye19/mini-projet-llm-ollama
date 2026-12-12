"""Communication avec le serveur Ollama via son API HTTP locale.

Endpoints utilisés :
- GET  /api/tags  -> liste des modèles installés localement
- POST /api/chat  -> envoi d'une conversation, réponse (streaming ou non)
"""

import json

import requests

from config import OLLAMA_BASE_URL, REQUEST_TIMEOUT


class OllamaConnectionError(Exception):
    """Levée quand le serveur Ollama est injoignable ou répond en erreur."""


def is_server_running() -> bool:
    """Vérifie rapidement si Ollama répond sur OLLAMA_BASE_URL."""
    try:
        response = requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=3)
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False


def list_models() -> list[str]:
    """Retourne la liste des modèles installés localement dans Ollama.

    Lève OllamaConnectionError si le serveur est injoignable.
    """
    try:
        response = requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
    except requests.exceptions.RequestException as exc:
        raise OllamaConnectionError(
            "Impossible de contacter Ollama. Vérifiez qu'il est bien démarré "
            "(commande `ollama serve`)."
        ) from exc

    data = response.json()
    return [model["name"] for model in data.get("models", [])]


def chat_stream(messages: list[dict], model: str, temperature: float = 0.7):
    """Envoie une conversation à Ollama et renvoie un générateur de morceaux de texte.

    `messages` : liste de dicts {"role": "user"|"assistant"|"system", "content": str}
    """
    payload = {
        "model": model,
        "messages": messages,
        "stream": True,
        "options": {"temperature": temperature},
    }

    try:
        with requests.post(
            f"{OLLAMA_BASE_URL}/api/chat",
            json=payload,
            stream=True,
            timeout=REQUEST_TIMEOUT,
        ) as response:
            response.raise_for_status()
            for line in response.iter_lines():
                if not line:
                    continue
                chunk = json.loads(line)
                if "message" in chunk and "content" in chunk["message"]:
                    yield chunk["message"]["content"]
                if chunk.get("done"):
                    break
    except requests.exceptions.ConnectionError as exc:
        raise OllamaConnectionError(
            "Connexion à Ollama impossible. Lancez `ollama serve` et vérifiez "
            f"que le modèle '{model}' est installé (`ollama pull {model}`)."
        ) from exc
    except requests.exceptions.Timeout as exc:
        raise OllamaConnectionError(
            "Le modèle met trop de temps à répondre (timeout)."
        ) from exc
    except requests.exceptions.HTTPError as exc:
        raise OllamaConnectionError(
            f"Ollama a renvoyé une erreur : {exc.response.status_code} - "
            f"{exc.response.text}"
        ) from exc


def chat(messages: list[dict], model: str, temperature: float = 0.7) -> str:
    """Variante non-streaming : renvoie la réponse complète sous forme de chaîne."""
    return "".join(chat_stream(messages, model, temperature))
