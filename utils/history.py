"""Gestion de l'historique d'une conversation."""

from datetime import datetime


class ConversationHistory:
    """Stocke les échanges (utilisateur / assistant) d'une conversation.

    Ne stocke volontairement pas le prompt système : il est géré séparément
    par l'appelant et reconstruit à chaque appel via `to_ollama_messages`.
    """

    def __init__(self):
        self._messages: list[dict] = []

    def add_user_message(self, content: str) -> None:
        self._add("user", content)

    def add_assistant_message(self, content: str) -> None:
        self._add("assistant", content)

    def _add(self, role: str, content: str) -> None:
        self._messages.append(
            {
                "role": role,
                "content": content,
                "timestamp": datetime.now().strftime("%H:%M:%S"),
            }
        )

    def reset(self) -> None:
        self._messages.clear()

    def is_empty(self) -> bool:
        return len(self._messages) == 0

    def get_messages(self) -> list[dict]:
        """Renvoie les messages tels qu'affichés dans l'UI (avec timestamp)."""
        return self._messages

    def to_ollama_messages(self, system_prompt: str | None = None) -> list[dict]:
        """Convertit l'historique au format attendu par l'API Ollama
        (liste de {"role", "content"}, sans le timestamp)."""
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        for msg in self._messages:
            messages.append({"role": msg["role"], "content": msg["content"]})
        return messages

    def to_text(self) -> str:
        """Export texte brut de la conversation (pour téléchargement)."""
        lines = []
        for msg in self._messages:
            speaker = "Utilisateur" if msg["role"] == "user" else "Assistant"
            lines.append(f"[{msg['timestamp']}] {speaker} : {msg['content']}")
        return "\n\n".join(lines)
