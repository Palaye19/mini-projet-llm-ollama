"""Interface Streamlit de l'assistant conversationnel basé sur Ollama."""

import streamlit as st

import llm
from config import DEFAULT_MODEL, DEFAULT_SYSTEM_PROMPT, DEFAULT_TEMPERATURE, FALLBACK_MODELS
from utils.history import ConversationHistory

st.set_page_config(page_title="Assistant LLM local", page_icon="🤖", layout="centered")


def init_session_state() -> None:
    if "history" not in st.session_state:
        st.session_state.history = ConversationHistory()
    if "system_prompt" not in st.session_state:
        st.session_state.system_prompt = DEFAULT_SYSTEM_PROMPT
    if "available_models" not in st.session_state:
        st.session_state.available_models = None  # chargé paresseusement


def load_available_models() -> list[str]:
    if st.session_state.available_models is not None:
        return st.session_state.available_models

    try:
        models = llm.list_models()
    except llm.OllamaConnectionError:
        models = []

    st.session_state.available_models = models or FALLBACK_MODELS
    return st.session_state.available_models


def render_sidebar() -> tuple[str, float]:
    with st.sidebar:
        st.header("⚙️ Paramètres")

        server_ok = llm.is_server_running()
        if server_ok:
            st.success("Ollama : connecté")
        else:
            st.error("Ollama : injoignable (lancez `ollama serve`)")

        models = load_available_models()
        selected_model = st.selectbox("Modèle LLM", options=models, index=0)

        temperature = st.slider(
            "Température (créativité)",
            min_value=0.0,
            max_value=1.5,
            value=DEFAULT_TEMPERATURE,
            step=0.1,
        )

        st.session_state.system_prompt = st.text_area(
            "Prompt système",
            value=st.session_state.system_prompt,
            height=120,
            help="Définit le comportement général de l'assistant.",
        )

        st.divider()

        col1, col2 = st.columns(2)
        with col1:
            if st.button("🗑️ Réinitialiser", use_container_width=True):
                st.session_state.history.reset()
                st.rerun()
        with col2:
            history: ConversationHistory = st.session_state.history
            st.download_button(
                "💾 Exporter (.txt)",
                data=history.to_text() if not history.is_empty() else "",
                file_name="conversation.txt",
                mime="text/plain",
                disabled=history.is_empty(),
                use_container_width=True,
            )

        with st.expander("📜 Historique brut"):
            if history.is_empty():
                st.caption("Aucun échange pour le moment.")
            else:
                for msg in history.get_messages():
                    role = "🧑 Utilisateur" if msg["role"] == "user" else "🤖 Assistant"
                    st.caption(f"[{msg['timestamp']}] {role}")
                    st.text(msg["content"])

        return selected_model, temperature


def render_conversation() -> None:
    history: ConversationHistory = st.session_state.history
    for msg in history.get_messages():
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])


def handle_user_input(model: str, temperature: float) -> None:
    user_input = st.chat_input("Écrivez votre message...")
    if not user_input:
        return

    history: ConversationHistory = st.session_state.history
    history.add_user_message(user_input)

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_response = ""
        try:
            ollama_messages = history.to_ollama_messages(st.session_state.system_prompt)
            for chunk in llm.chat_stream(ollama_messages, model=model, temperature=temperature):
                full_response += chunk
                placeholder.markdown(full_response + "▌")
            placeholder.markdown(full_response)
        except llm.OllamaConnectionError as exc:
            full_response = f"⚠️ {exc}"
            placeholder.error(full_response)

    history.add_assistant_message(full_response)


def main() -> None:
    init_session_state()
    st.title("🤖 Assistant conversationnel local")
    st.caption("Propulsé par Ollama — vos données restent sur votre machine.")

    selected_model, temperature = render_sidebar()
    render_conversation()
    handle_user_input(selected_model, temperature)


if __name__ == "__main__":
    main()
