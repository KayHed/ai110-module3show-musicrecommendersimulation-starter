
from pathlib import Path
from .recommender import load_songs, recommend_songs


def main() -> None:
    """Load the catalog and display the top five recommendations."""

    csv_path = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "songs.csv"
    )

    songs = load_songs(csv_path)

    user_prefs = {
        "favorite_genre": "pop",
        "favorite_mood": "happy",
        "target_energy": 0.8,
        "likes_acoustic": False
    }

    print("=== VibeMatch 1.0 ===")
    print(f"Loaded songs: {len(songs)}")
    print(f"Genre: {user_prefs['favorite_genre']}")
    print(f"Mood: {user_prefs['favorite_mood']}")
    print(f"Target energy: {user_prefs['target_energy']}")
    print(f"Prefers acoustic: {user_prefs['likes_acoustic']}")

    recommendations = recommend_songs(
        user_prefs,
        songs,
        k=5
    )

    print("\nTop recommendations:\n")

    for rank, (song, score, explanation) in enumerate(
        recommendations, 1
    ):
        print(f"{rank}. {song['title']} - {song['artist']}")
        print(f"   Score: {score:.2f} / 4.50")
        print(f"   Because: {explanation}\n")


if __name__ == "__main__":
    main()
