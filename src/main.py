"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

from recommender import load_songs, recommend_songs


def print_recommendations(label, user_prefs, songs, k=5):
    """Run the recommender for one profile and print its top k results."""
    print("=" * 60)
    print(f"Profile: {label}")
    print(f"  {user_prefs}")
    print("=" * 60)

    recommendations = recommend_songs(user_prefs, songs, k=k)
    for number, rec in enumerate(recommendations, start=1):
        song, score, explanation = rec
        print(f"{number}. {song['title']} (Score: {score:.2f})")
        print(f"   Because: {explanation}")
        print()


def main() -> None:
    songs = load_songs("data/songs.csv")

    # Starter example profile
    user_prefs = {
        "genre": "pop",
        "mood": "happy",
        "energy": 0.8,
        "danceability": 0.75,
        "valence": 0.8,
        "tempo_bpm": 120.0,
    }

    # Additional profiles for stress testing the recommender.
    high_energy_pop = {
        "genre": "pop",
        "mood": "intense",
        "energy": 0.92,
        "danceability": 0.88,
        "valence": 0.78,
        "tempo_bpm": 132.0,
    }

    chill_lofi = {
        "genre": "lofi",
        "mood": "chill",
        "energy": 0.38,
        "danceability": 0.60,
        "valence": 0.58,
        "tempo_bpm": 76.0,
    }

    deep_intense_rock = {
        "genre": "rock",
        "mood": "intense",
        "energy": 0.90,
        "danceability": 0.60,
        "valence": 0.48,
        "tempo_bpm": 150.0,
    }

    # --- Adversarial / edge-case profiles (Phase 4 stress tests) ---

    # 1. Conflicting: hype body, sad heart.
    # Wants fast, high-energy, danceable AND deeply sad (valence 0.05).
    # No song satisfies both; exposes additive scoring's inability to
    # detect an unsatisfiable profile.
    conflicting_hype_sad = {
        "genre": "classical",
        "mood": "melancholy",
        "energy": 0.95,
        "danceability": 0.92,
        "valence": 0.05,
        "tempo_bpm": 150.0,
    }

    # 2. Genre that should match but doesn't.
    # "EDM" never == "house", so the +0.25 genre weight silently
    # evaporates even though Pulse Republic is the obvious match.
    genre_should_match = {
        "genre": "EDM",
        "mood": "euphoric",
        "energy": 0.90,
        "danceability": 0.90,
        "valence": 0.85,
        "tempo_bpm": 128.0,
    }

    # 3. Out-of-range / malformed inputs.
    # energy > 1, negative danceability, tempo way past the /100 cutoff.
    # No input validation; tempo term clamps to 0 for the whole catalog.
    out_of_range_inputs = {
        "genre": "pop",
        "mood": "happy",
        "energy": 1.6,
        "danceability": -0.3,
        "valence": 0.8,
        "tempo_bpm": 320.0,
    }

    # Original starter output (unchanged behavior).
    print("\nTop recommendations:\n")
    recommendations = recommend_songs(user_prefs, songs, k=5)
    for number, rec in enumerate(recommendations, start=1):
        song, score, explanation = rec
        print(f"{number}. {song['title']} (Score: {score:.2f})")
        print(f"   Because: {explanation}")
        print()

    # Edge-case stress tests.
    print("\n########## EDGE-CASE STRESS TESTS ##########\n")
    print_recommendations("1. Conflicting: hype body, sad heart", conflicting_hype_sad, songs)
    print_recommendations("2. Genre that should match but doesn't", genre_should_match, songs)
    print_recommendations("3. Out-of-range / malformed inputs", out_of_range_inputs, songs)


if __name__ == "__main__":
    main()
