import csv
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
    likes_acoustic: bool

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
    """Load songs from a CSV file and convert numeric fields."""
    songs: List[Dict] = []
    with open(csv_path, newline="") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            row["id"] = int(row["id"])
            row["energy"] = float(row["energy"])
            row["tempo_bpm"] = float(row["tempo_bpm"])
            row["valence"] = float(row["valence"])
            row["danceability"] = float(row["danceability"])
            row["acousticness"] = float(row["acousticness"])
            songs.append(row)
    return songs

def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """Score one song against the user's preferences and return the reasons."""
    score = 0.0
    reasons: List[str] = []

    if song["genre"] == user_prefs["genre"]:
        score += 0.25
        reasons.append("genre match (+0.25)")

    if song["mood"] == user_prefs["mood"]:
        score += 0.13
        reasons.append("mood match (+0.13)")

    energy_points = max(0, 1 - abs(song["energy"] - user_prefs["energy"])) * 0.16
    score += energy_points
    reasons.append(f"energy similarity (+{energy_points:.2f})")

    danceability_points = max(0, 1 - abs(song["danceability"] - user_prefs["danceability"])) * 0.16
    score += danceability_points
    reasons.append(f"danceability similarity (+{danceability_points:.2f})")

    valence_points = max(0, 1 - abs(song["valence"] - user_prefs["valence"])) * 0.15
    score += valence_points
    reasons.append(f"valence similarity (+{valence_points:.2f})")

    tempo_points = max(0, 1 - abs(song["tempo_bpm"] - user_prefs["tempo_bpm"]) / 100) * 0.15
    score += tempo_points
    reasons.append(f"tempo similarity (+{tempo_points:.2f})")

    return (score, reasons)

def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """Return the top k songs ranked from highest to lowest score."""
    results: List[Tuple[Dict, float, str]] = []
    for song in songs:
        score, reasons = score_song(user_prefs, song)
        explanation = ", ".join(reasons)
        results.append((song, score, explanation))

    results.sort(key=lambda result: result[1], reverse=True)
    return results[:k]
