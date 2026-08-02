"""
Gemini client wrapper for the Music Recommender's RAG explanations.

Adapted from the DocuBot GeminiClient template: same GEMINI_API_KEY env var,
same google-genai SDK, same defensive style (never let an LLM failure crash
the app — fall back to a safe default instead).
"""

import json
import logging
import os
import re

from google import genai

GEMINI_MODEL_NAME = "gemini-flash-latest"

logger = logging.getLogger(__name__)

_CODE_FENCE_RE = re.compile(r"^```(?:json)?|```$", re.MULTILINE)


class GeminiClient:
    """
    Simple wrapper around the Gemini model.

    Usage:
        client = GeminiClient()
        results = client.explain_recommendations(items, fallback_texts)
    """

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise RuntimeError(
                "Missing GEMINI_API_KEY environment variable. "
                "Set it in your shell or .env file to enable LLM features."
            )

        self.client = genai.Client(api_key=api_key)

    def explain_recommendations(self, items, fallback_texts):
        """
        Generates short, natural-language explanations for several songs in a
        single Gemini call, grounded only in each song's score breakdown and
        retrieved knowledge-corpus snippets.

        items: list of {"song": dict, "score": float, "reasons_text": str,
                         "snippets": [(tag, text), ...]}.
        fallback_texts: {title: fallback_text} — the existing template
            explanation per song, used as the guardrail fallback.

        Returns {title: (text, used_fallback)} for every title in
        fallback_texts. On a whole-call failure (network error, empty
        response, invalid JSON), every title falls back. If the call
        succeeds but a specific title is missing from the response, only
        that title falls back — the rest keep their real explanations.
        """
        song_blocks = []
        for item in items:
            song = item["song"]
            snippet_text = "\n".join(f"  [{tag}] {text}" for tag, text in item["snippets"])
            song_blocks.append(
                f'- "{song["title"]}" by {song["artist"]} '
                f'(genre: {song["genre"]}, mood: {song["mood"]}), score {item["score"]:.2f}\n'
                f'  Scoring reasons: {item["reasons_text"]}\n'
                f'  Background notes:\n{snippet_text if snippet_text else "  (none available)"}'
            )

        prompt = f"""
You are explaining {len(items)} music recommendations to a listener in one response.

For each song below, write a short (2-3 sentence) natural-language
explanation of why it fits the listener, in plain conversational language.
Rules:
- Base each explanation only on that song's scoring reasons and background notes.
- Do not invent lyrics, chart history, or facts not given below.
- Do not mix details between songs.

Songs:
{chr(10).join(song_blocks)}

Respond with ONLY a JSON object mapping each song's exact title to its
explanation string, and nothing else. Example shape:
{{"Song Title A": "explanation...", "Song Title B": "explanation..."}}
"""

        try:
            response = self.client.models.generate_content(
                model=GEMINI_MODEL_NAME,
                contents=prompt,
            )
            text = (response.text or "").strip()
            text = _CODE_FENCE_RE.sub("", text).strip()
            if not text:
                raise ValueError("empty response from Gemini")
            parsed = json.loads(text)
            if not isinstance(parsed, dict):
                raise ValueError("expected a JSON object mapping titles to explanations")
        except Exception as e:
            logger.warning(
                "Gemini batch explanation failed (%s: %s); using fallback text for all %d song(s).",
                type(e).__name__, e, len(fallback_texts),
            )
            return {title: (fallback, True) for title, fallback in fallback_texts.items()}

        results = {}
        for title, fallback in fallback_texts.items():
            explanation = parsed.get(title)
            if isinstance(explanation, str) and explanation.strip():
                results[title] = (explanation.strip(), False)
            else:
                logger.warning(
                    "Gemini batch response missing explanation for %r; using fallback text.", title,
                )
                results[title] = (fallback, True)
        return results
