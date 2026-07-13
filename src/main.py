"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

from recommender import load_songs, recommend_songs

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


def print_recommendations(name: str, user_prefs: dict, songs: list, k: int = 5) -> None:
    print(f"\n=== {name} ===")

    print("\nUser profile:\n")
    for key, value in user_prefs.items():
        print(f"  {key}: {value}")

    print("\nTop recommendations:\n")
    for song, score, explanation in recommend_songs(user_prefs, songs, k=k):
        print(f"{song['title']} - Score: {score:.2f}")
        print(f"Because: {explanation}")
        print()


def main() -> None:
    songs = load_songs("data/songs.csv")

    for name, user_prefs in PROFILES.items():
        print_recommendations(name, user_prefs, songs, k=5)


if __name__ == "__main__":
    main()
