"""
Streamlit frontend for the ABC Store AI Customer Support Chatbot.
Handles UI, session memory, categorization, sentiment display, and chat export.
"""

from datetime import datetime
from pathlib import Path
from typing import Optional

import streamlit as st
from dotenv import load_dotenv

import chatbot.knowledge_base as knowledge_base
from chatbot.categorizer import categorize_query
from chatbot.gemini_service import GeminiService
from chatbot.sentiment import detect_sentiment

load_dotenv()

# Paths for exported conversation files
EXPORTS_DIR = Path(__file__).parent / "exports"


def init_session_state() -> None:
    """Initialize Streamlit session variables on first load."""
    if "messages" not in st.session_state:
        # Each message: role, content, timestamp, sentiment (user), category (assistant)
        st.session_state.messages = []
    if "gemini_service" not in st.session_state:
        st.session_state.gemini_service = None


def get_gemini_service() -> GeminiService:
    """Create or reuse the Gemini service instance."""
    service = st.session_state.gemini_service
    if service is None:
        st.session_state.gemini_service = GeminiService()
    elif getattr(service, "company_name", None) != knowledge_base.COMPANY_NAME:
        st.session_state.gemini_service = GeminiService()
    return st.session_state.gemini_service


def format_timestamp(dt: datetime) -> str:
    """Format datetime for display in the chat UI."""
    return dt.strftime("%Y-%m-%d %H:%M:%S")


def build_export_content() -> str:
    """Build plain-text export of the full conversation."""
    lines = [
        f"{knowledge_base.COMPANY_NAME} - Customer Support Chat Export",
        f"Exported: {format_timestamp(datetime.now())}",
        "=" * 50,
        "",
    ]

    for msg in st.session_state.messages:
        role = "Customer" if msg["role"] == "user" else "Assistant"
        lines.append(f"[{msg['timestamp']}] {role}:")
        lines.append(msg["content"])

        if msg["role"] == "user" and msg.get("sentiment"):
            lines.append(f"  (Sentiment: {msg['sentiment']})")
        if msg["role"] == "assistant" and msg.get("category"):
            lines.append(f"  (Category: {msg['category']})")

        lines.append("")

    return "\n".join(lines)


def export_conversation() -> Optional[str]:
    """
    Write conversation to exports/ folder and return the file path.
    Returns None if there are no messages to export.
    """
    if not st.session_state.messages:
        return None

    EXPORTS_DIR.mkdir(exist_ok=True)
    filename = f"chat_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    filepath = EXPORTS_DIR / filename

    filepath.write_text(build_export_content(), encoding="utf-8")
    return str(filepath)


def render_sidebar() -> None:
    """Render company info and action buttons in the sidebar."""
    with st.sidebar:
        st.title(f"About {knowledge_base.COMPANY_NAME}")
        st.markdown(f"**Company:** {knowledge_base.COMPANY_NAME}")
        st.markdown("**Policies:**")
        st.markdown(f"- {knowledge_base.POLICIES['refunds']}")
        st.markdown(f"- {knowledge_base.POLICIES['delivery']}")
        st.markdown(f"- {knowledge_base.POLICIES['order_tracking']}")
        st.markdown(f"- **Email:** {knowledge_base.POLICIES['support_email']}")
        st.markdown(f"- **Phone:** {knowledge_base.POLICIES['support_phone']}")

        st.divider()

        if st.button("Export Chat", use_container_width=True):
            path = export_conversation()
            if path:
                st.success(f"Saved to `{path}`")
                with open(path, "r", encoding="utf-8") as f:
                    st.download_button(
                        label="Download Export",
                        data=f.read(),
                        file_name=Path(path).name,
                        mime="text/plain",
                        use_container_width=True,
                    )
            else:
                st.warning("No messages to export yet.")

        if st.button("Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

        st.divider()
        st.caption("Built by Reyajul Alam")


def render_message(msg: dict) -> None:
    """Render a single chat message with metadata badges."""
    role = msg["role"]
    avatar = "🧑" if role == "user" else "🤖"
    label = "You" if role == "user" else "Support Assistant"

    with st.chat_message(role, avatar=avatar):
        st.markdown(f"**{label}** · `{msg['timestamp']}`")

        # Show sentiment badge on user messages
        if role == "user" and msg.get("sentiment"):
            sentiment = msg["sentiment"]
            emoji = {"Positive": "😊", "Neutral": "😐", "Negative": "😞"}.get(
                sentiment, "😐"
            )
            st.caption(f"{emoji} Sentiment: **{sentiment}**")

        # Show category badge on assistant messages
        if role == "assistant" and msg.get("category"):
            st.caption(f"📂 Category: **{msg['category']}**")

        st.markdown(msg["content"])


def handle_user_input(user_input: str) -> None:
    """Process a new user message: analyze, call Gemini, store response."""
    timestamp = format_timestamp(datetime.now())
    sentiment = detect_sentiment(user_input)
    category = categorize_query(user_input)

    # Append user message to session history
    st.session_state.messages.append({
        "role": "user",
        "content": user_input,
        "timestamp": timestamp,
        "sentiment": sentiment,
    })

    # Build history for Gemini (role + content only)
    history = [
        {"role": m["role"], "content": m["content"]}
        for m in st.session_state.messages[:-1]
    ]

    try:
        service = get_gemini_service()
        with st.spinner("Thinking..."):
            response_text = service.generate_response(
                user_message=user_input,
                category=category,
                history=history,
            )
    except ValueError as exc:
        response_text = str(exc)
    except Exception as exc:
        from chatbot.gemini_service import _friendly_api_error
        response_text = _friendly_api_error(exc)

    # Append assistant reply with detected category
    st.session_state.messages.append({
        "role": "assistant",
        "content": response_text,
        "timestamp": format_timestamp(datetime.now()),
        "category": category,
    })


def main() -> None:
    """Main Streamlit application entry point."""
    st.set_page_config(
        page_title=f"{knowledge_base.COMPANY_NAME} Support",
        page_icon="💬",
        layout="wide",
    )

    init_session_state()
    render_sidebar()

    st.title(f"💬 {knowledge_base.COMPANY_NAME} Customer Support")
    st.caption(
        "Ask about orders, refunds, delivery, payments, or your account. "
        "Powered by Google Gemini."
    )

    # Render existing conversation from session memory
    for msg in st.session_state.messages:
        render_message(msg)

    # Chat input at the bottom of the page
    if prompt := st.chat_input("Type your question here..."):
        handle_user_input(prompt)
        st.rerun()


if __name__ == "__main__":
    main()
