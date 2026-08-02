"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

import logging
import os

from dotenv import load_dotenv

from src.recommender import load_songs, recommend_songs
from src.retriever import load_corpus, retrieve
from src.llm_client import GeminiClient

load_dotenv()

logger = logging.getLogger(__name__)


def _setup_logging() -> None:
    os.makedirs("logs", exist_ok=True)
    logging.basicConfig(
        filename="logs/run.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )


def _build_gemini_client() -> "GeminiClient | None":
    try:
        return GeminiClient()
    except RuntimeError as e:
        logger.warning("Gemini client unavailable (%s); using template explanations only.", e)
        return None

# Taste profiles: target values for each song attribute in data/songs.csv.
# Categorical keys (genre, mood) are exact-match targets; numeric keys
# (target_*) are "closer is better" targets, not just higher-is-better.
PROFILES = {
    "High-Energy Pop": {
        "favorite_genre": "pop",
        "favorite_mood": "happy",
        "target_energy": 0.85,
        "target_valence": 0.85,
        "target_danceability": 0.85,
        "target_acousticness": 0.10,
        "target_tempo_bpm": 125,
    },
    "Chill Lofi": {
        "favorite_genre": "lofi",
        "favorite_mood": "chill",
        "target_energy": 0.40,
        "target_valence": 0.60,
        "target_danceability": 0.60,
        "target_acousticness": 0.75,
        "target_tempo_bpm": 78,
    },
    "Deep Intense Rock": {
        "favorite_genre": "rock",
        "favorite_mood": "intense",
        "target_energy": 0.90,
        "target_valence": 0.50,
        "target_danceability": 0.65,
        "target_acousticness": 0.10,
        "target_tempo_bpm": 150,
    },
    # Adversarial / edge case: internally contradictory targets.
    # - favorite_mood "sad" doesn't exist anywhere in songs.csv, so the
    #   mood bonus can never be achieved.
    # - high energy + high acousticness + high danceability + low valence
    #   is a combination that doesn't correspond to any real song in the
    #   catalog (these features are correlated in practice), so no song
    #   should be able to score well on every numeric feature at once.
    "Adversarial: Conflicting Signals": {
        "favorite_genre": "metal",
        "favorite_mood": "sad",
        "target_energy": 0.90,
        "target_valence": 0.10,
        "target_danceability": 0.90,
        "target_acousticness": 0.90,
        "target_tempo_bpm": 150,
    },
}


BATCH_SIZE = 3


def print_recommendations(
    name: str, user_prefs: dict, songs: list, corpus: dict, gemini_client, k: int = 5
) -> None:
    print(f"\n=== {name} ===")

    print("\nUser profile:\n")
    for key, value in user_prefs.items():
        print(f"  {key}: {value}")

    print("\nTop recommendations:\n")
    results = recommend_songs(user_prefs, songs, k=k)
    snippets_by_title = {
        song["title"]: retrieve(corpus, song["genre"], song["mood"])
        for song, _, _ in results
    }

    llm_texts = {}
    if gemini_client is not None:
        batch = results[:BATCH_SIZE]
        items = [
            {
                "song": song,
                "score": score,
                "reasons_text": explanation,
                "snippets": snippets_by_title[song["title"]],
            }
            for song, score, explanation in batch
        ]
        fallback_texts = {song["title"]: explanation for song, _, explanation in batch}
        llm_texts = gemini_client.explain_recommendations(items, fallback_texts)

    for song, score, explanation in results:
        if song["title"] in llm_texts:
            text, used_fallback = llm_texts[song["title"]]
        else:
            text, used_fallback = explanation, True

        logger.info(
            "profile=%r song=%r retrieved_tags=%s used_fallback=%s",
            name, song["title"], [tag for tag, _ in snippets_by_title[song["title"]]], used_fallback,
        )

        print(f"{song['title']} - Score: {score:.2f}")
        print(f"Because: {text}")
        print()


def main() -> None:
    _setup_logging()
    songs = load_songs("data/songs.csv")
    corpus = load_corpus("data/knowledge.md")
    gemini_client = _build_gemini_client()

    # Free-tier Gemini quota is 5 requests/minute. Until the agentic phase
    # adds a real per-request budget, each run spends its one live LLM call
    # (batching up to BATCH_SIZE songs in one prompt) on the first profile
    # only; every other profile uses the template explanation directly.
    for i, (name, user_prefs) in enumerate(PROFILES.items()):
        client_for_profile = gemini_client if i == 0 else None
        print_recommendations(name, user_prefs, songs, corpus, client_for_profile, k=5)


if __name__ == "__main__":
    main()
