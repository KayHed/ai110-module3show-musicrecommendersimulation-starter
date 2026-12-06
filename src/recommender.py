import csv
from dataclasses import dataclass, asdict
from typing import List, Dict, Tuple


@dataclass
class Song:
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
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool


GENRE_WEIGHT = 2.0
MOOD_WEIGHT = 1.0
ENERGY_WEIGHT = 1.0
ACOUSTIC_WEIGHT = 0.5


def load_songs(csv_path: str) -> List[Dict]:
    """Load song metadata and convert numerical CSV fields."""
    songs = []
    numeric_fields = (
        "energy", "tempo_bpm", "valence",
        "danceability", "acousticness"
    )

    with open(csv_path, encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            row["id"] = int(row["id"])
            for field in numeric_fields:
                row[field] = float(row[field])
            songs.append(row)

    return songs


def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """Calculate weighted compatibility and explain each contribution."""
    genre = user_prefs.get("favorite_genre", user_prefs.get("genre", ""))
    mood = user_prefs.get("favorite_mood", user_prefs.get("mood", ""))
    energy = float(user_prefs.get("target_energy", user_prefs.get("energy", 0.5)))
    acoustic_target = 1.0 if user_prefs.get("likes_acoustic", False) else 0.0

    if not 0 <= energy <= 1:
        raise ValueError("Target energy must be between 0 and 1.")

    genre_match = song["genre"].strip().lower() == genre.strip().lower()
    mood_match = song["mood"].strip().lower() == mood.strip().lower()

    genre_points = GENRE_WEIGHT if genre_match else 0.0
    mood_points = MOOD_WEIGHT if mood_match else 0.0
    energy_points = ENERGY_WEIGHT * (1 - abs(song["energy"] - energy))
    acoustic_points = ACOUSTIC_WEIGHT * (1 - abs(song["acousticness"] - acoustic_target))

    reasons = [
        f"Genre {'match' if genre_match else 'mismatch'} (+{genre_points:.2f})",
        f"Mood {'match' if mood_match else 'mismatch'} (+{mood_points:.2f})",
        f"Energy similarity (+{energy_points:.2f})",
        f"Acousticness similarity (+{acoustic_points:.2f})"
    ]
    score = genre_points + mood_points + energy_points + acoustic_points
    return score, reasons


def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """Return the top k songs, scores, and readable explanations."""
    ranked = []
    for song in songs:
        score, reasons = score_song(user_prefs, song)
        ranked.append((song, score, "; ".join(reasons)))

    ranked = sorted(ranked, key=lambda item: item[1], reverse=True)
    return ranked[:max(0, k)]


class Recommender:
    """Expose the shared recommendation logic through Song objects."""

    def __init__(self, songs: List[Song]):
        self.songs = songs

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        """Return the original Song objects ranked by compatibility."""
        prefs = asdict(user)
        ranked = sorted(
            self.songs,
            key=lambda song: score_song(prefs, asdict(song))[0],
            reverse=True
        )
        return ranked[:max(0, k)]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        """Explain how a song earned its compatibility score."""
        score, reasons = score_song(asdict(user), asdict(song))
        return f"Score: {score:.2f}. " + "; ".join(reasons)
