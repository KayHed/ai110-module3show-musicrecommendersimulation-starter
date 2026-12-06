from pathlib import Path
from . import recommender as rec


PROFILES = {
    "High-Energy Pop": dict(favorite_genre="pop", favorite_mood="happy",
                            target_energy=0.8, likes_acoustic=False),
    "Chill Lofi": dict(favorite_genre="lofi", favorite_mood="chill",
                      target_energy=0.35, likes_acoustic=True),
    "Intense Rock": dict(favorite_genre="rock", favorite_mood="intense",
                        target_energy=0.95, likes_acoustic=False),
    "Edge Case: Sad High-Energy Pop": dict(favorite_genre="pop", favorite_mood="sad",
                                          target_energy=0.9, likes_acoustic=False),
}


def show_recommendations(name, prefs, songs):
    """Print ranked songs and score explanations for a profile."""
    max_score = (rec.GENRE_WEIGHT + rec.MOOD_WEIGHT +
                 rec.ENERGY_WEIGHT + rec.ACOUSTIC_WEIGHT)
    print(f"\n=== {name} ===")
    print(f"Genre: {prefs['favorite_genre']} | Mood: {prefs['favorite_mood']} | "
          f"Energy: {prefs['target_energy']} | Acoustic: {prefs['likes_acoustic']}")
    results = rec.recommend_songs(prefs, songs, k=5)
    for rank, (song, score, explanation) in enumerate(results, 1):
        print(f"{rank}. {song['title']} - {song['artist']} | Score: {score:.2f}/{max_score:.2f}")
        print(f"   Because: {explanation}")
    return results


def main():
    """Evaluate diverse profiles and compare an alternative weighting scheme."""
    csv_path = Path(__file__).resolve().parent.parent / "data" / "songs.csv"
    songs = rec.load_songs(csv_path)
    print(f"VibeMatch 1.0 | Loaded songs: {len(songs)}")
    print("\n--- BASELINE: genre=2, mood=1, energy=1, acousticness=0.5 ---")
    for name, prefs in PROFILES.items():
        show_recommendations(name, prefs, songs)

    # Temporarily halve the genre weight and double the energy weight.
    original_genre, original_energy = rec.GENRE_WEIGHT, rec.ENERGY_WEIGHT
    try:
        rec.GENRE_WEIGHT = original_genre / 2
        rec.ENERGY_WEIGHT = original_energy * 2
        print("\n--- EXPERIMENT: genre=1, mood=1, energy=2, acousticness=0.5 ---")
        show_recommendations("High-Energy Pop", PROFILES["High-Energy Pop"], songs)
        show_recommendations("Edge Case: Sad High-Energy Pop",
                             PROFILES["Edge Case: Sad High-Energy Pop"], songs)
    finally:
        rec.GENRE_WEIGHT, rec.ENERGY_WEIGHT = original_genre, original_energy


if __name__ == "__main__":
    main()
