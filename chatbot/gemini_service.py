"""
Google Gemini API integration for generating customer support responses.
Handles conversation history and injects category context into each request.
"""

import os
import re
from typing import List, Dict

import google.generativeai as genai
from dotenv import load_dotenv
from google.api_core import exceptions as google_exceptions

import chatbot.knowledge_base as knowledge_base

load_dotenv()

# gemini-2.0-flash was shut down June 2026 — use current free-tier models
DEFAULT_MODEL = "gemini-2.5-flash"
FALLBACK_MODELS = ["gemini-2.5-flash-lite"]


def _models_to_try() -> List[str]:
    """Build ordered model list: env override first, then defaults."""
    primary = os.getenv("GEMINI_MODEL", DEFAULT_MODEL).strip()
    candidates = [primary]
    for model in FALLBACK_MODELS:
        if model not in candidates:
            candidates.append(model)
    return candidates


def _friendly_api_error(exc: Exception) -> str:
    """Convert raw API errors into short, actionable messages for the UI."""
    message = str(exc)
    support_email = knowledge_base.POLICIES["support_email"]

    if "limit: 0" in message or "RESOURCE_EXHAUSTED" in message:
        return (
            "This Gemini model is not available on your API plan (quota limit is 0). "
            "The app now uses gemini-2.5-flash by default. Restart the app and try again. "
            "If it still fails, create a new API key at https://aistudio.google.com/apikey "
            "or enable billing on your Google Cloud project."
        )

    if "429" in message or "quota" in message.lower():
        retry_match = re.search(r"retry in (\d+)", message, re.IGNORECASE)
        if retry_match:
            seconds = retry_match.group(1)
            return (
                f"Rate limit reached. Please wait about {seconds} seconds and try again."
            )
        return "Rate limit reached. Please wait a minute and try again."

    if "403" in message or "PERMISSION_DENIED" in message:
        return (
            "API access denied for this model or project. "
            "Verify your API key at https://aistudio.google.com/apikey."
        )

    if "API key not valid" in message or "API_KEY_INVALID" in message:
        return (
            "Invalid API key. Check GEMINI_API_KEY in your .env file "
            "(get a key from https://aistudio.google.com/apikey)."
        )

    return f"Sorry, something went wrong: {message}"


class GeminiService:
    """Wrapper around the Gemini API for chat-based customer support."""

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY not found. Add it to your .env file."
            )

        genai.configure(api_key=api_key)
        self.refresh_system_instruction()
        self.active_model = _models_to_try()[0]

    def refresh_system_instruction(self) -> None:
        """Reload the prompt so branding changes apply immediately."""
        self.system_instruction = knowledge_base.get_system_prompt()
        self.company_name = knowledge_base.COMPANY_NAME

    def _generate_with_model(
        self,
        model_name: str,
        prompt: str,
    ) -> str:
        """Call a specific Gemini model and return the response text."""
        model = genai.GenerativeModel(
            model_name=model_name,
            system_instruction=self.system_instruction,
        )
        response = model.generate_content(prompt)

        if not response.text:
            return (
                "I'm sorry, I couldn't generate a response right now. "
                f"Please try again or contact {knowledge_base.POLICIES['support_email']}."
            )

        return response.text.strip()

    def _build_prompt(
        self,
        user_message: str,
        category: str,
        history: List[Dict[str, str]],
    ) -> str:
        """
        Build a single prompt string that includes recent history,
        detected category, and the latest user message.
        """
        lines = [
            f"Detected query category: {category}",
            "",
            "Conversation so far:",
        ]

        for msg in history:
            role_label = "Customer" if msg["role"] == "user" else "Assistant"
            lines.append(f"{role_label}: {msg['content']}")

        lines.extend([
            "",
            f"Customer: {user_message}",
            "",
            f"Respond as the {knowledge_base.COMPANY_NAME} support assistant. "
            "Address the customer's latest message using company policies.",
        ])

        return "\n".join(lines)

    def generate_response(
        self,
        user_message: str,
        category: str,
        history: List[Dict[str, str]],
    ) -> str:
        """
        Generate an assistant reply, trying fallback models if quota is unavailable.
        """
        self.refresh_system_instruction()
        prompt = self._build_prompt(user_message, category, history)
        last_error = None

        for model_name in _models_to_try():
            try:
                text = self._generate_with_model(model_name, prompt)
                self.active_model = model_name
                return text
            except (
                google_exceptions.ResourceExhausted,
                google_exceptions.PermissionDenied,
                google_exceptions.InvalidArgument,
            ) as exc:
                last_error = exc
                # Try next model when this one has no quota or is blocked
                if "limit: 0" in str(exc) or "429" in str(exc) or "403" in str(exc):
                    continue
                raise
            except Exception as exc:
                last_error = exc
                if "limit: 0" in str(exc) or "429" in str(exc):
                    continue
                raise

        if last_error:
            return _friendly_api_error(last_error)

        return (
            "I'm sorry, I couldn't connect to Gemini right now. "
            "Please try again later."
        )
