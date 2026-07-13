import csv
import math
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass

@dataclass
class Song:
    """
    Represents a song and its attributes.
    Required by tests/test_recommender.py
    """
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float

@dataclass
class UserProfile:
    """
    Represents a user's taste preferences.
    Required by tests/test_recommender.py
    """
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    target_valence: float
    target_danceability: float
    target_acousticness: float
    target_tempo_bpm: float

class Recommender:
    """
    OOP implementation of the recommendation logic.
    Required by tests/test_recommender.py
    """
    def __init__(self, songs: List[Song]):
        self.songs = songs

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        # TODO: Implement recommendation logic
        return self.songs[:k]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        # TODO: Implement explanation logic
        return "Explanation placeholder"

def load_songs(csv_path: str) -> List[Dict]:
    """
    Loads songs from a CSV file.
    Required by src/main.py
    """
    songs = []
    with open(csv_path, newline="") as f:
        print("Loading songs...")
        reader = csv.DictReader(f)
        for row in reader:
            songs.append({
                "id": int(row["id"]),
                "title": row["title"],
                "artist": row["artist"],
                "genre": row["genre"],
                "mood": row["mood"],
                "energy": float(row["energy"]),
                "tempo_bpm": float(row["tempo_bpm"]),
                "valence": float(row["valence"]),
                "danceability": float(row["danceability"]),
                "acousticness": float(row["acousticness"]),
            })
        print(f"{len(songs)} songs loaded.")
    return songs

def score_song(
    user_prefs: Dict, song: Dict, tempo_range: Tuple[float, float] = (0.0, 0.0)
) -> Tuple[float, List[str]]:
    """
    Scores a single song against user preferences.
    Required by recommend_songs() and src/main.py

    Weighting recipe:
      - favorite_genre match: +3
      - favorite_mood match:  +2
      - energy/valence/danceability/acousticness: +1 * (1 - |diff|)
      - tempo_bpm: +1 * (1 - normalized log-distance), since a 10bpm gap
        near 40bpm is perceived as a much bigger change than the same
        10bpm gap near 200bpm
    """
    score = 0.0
    reasons = []

    if song["genre"] == user_prefs["favorite_genre"]:
        score += 3.0
        reasons.append("genre match (+3.0)")

    if song["mood"] == user_prefs["favorite_mood"]:
        score += 2.0
        reasons.append("mood match (+2.0)")

    numeric_features = [
        ("energy", "target_energy"),
        ("valence", "target_valence"),
        ("danceability", "target_danceability"),
        ("acousticness", "target_acousticness"),
    ]
    for song_key, pref_key in numeric_features:
        diff = abs(song[song_key] - user_prefs[pref_key])
        contribution = 1.0 * max(0.0, 1.0 - diff)
        score += contribution
        reasons.append(f"{song_key} closeness ({contribution:+.2f})")

    tempo_min, tempo_max = tempo_range
    if tempo_max > tempo_min:
        log_min, log_max = math.log(tempo_min), math.log(tempo_max)
        log_diff = abs(math.log(song["tempo_bpm"]) - math.log(user_prefs["target_tempo_bpm"]))
        normalized_diff = min(log_diff / (log_max - log_min), 1.0)
        tempo_contribution = 1.0 * (1.0 - normalized_diff)
    else:
        # Only one distinct tempo in the catalog: nothing to normalize against.
        tempo_contribution = 1.0
    score += tempo_contribution
    reasons.append(f"tempo closeness ({tempo_contribution:+.2f})")

    return score, reasons

def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """
    Functional implementation of the recommendation logic.
    Required by src/main.py
    """
    tempos = [song["tempo_bpm"] for song in songs]
    tempo_range = (min(tempos), max(tempos)) if tempos else (0.0, 0.0)

    scored = []
    for song in songs:
        score, reasons = score_song(user_prefs, song, tempo_range)
        scored.append((song, score, "; ".join(reasons)))

    scored.sort(key=lambda item: item[1], reverse=True)
    return scored[:k]
