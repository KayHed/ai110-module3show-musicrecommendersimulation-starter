# 🎵 Music Recommender Simulation


## Project Summary

VibeMatch 1.0 is a content-based music recommendation
simulator written in Python. It uses song attributes and
a user's musical preferences to calculate compatibility
scores and generate personalized recommendations.

The system also explains why each song was recommended,
making the recommendation process transparent and easier
to understand.

## How The System Works

Real-world recommendation systems such as Spotify and
YouTube analyze user behavior to suggest relevant content.
Collaborative filtering uses the behavior of users with
similar interests, while content-based filtering compares
the attributes of content against individual preferences.

VibeMatch uses content-based filtering because its dataset
contains song attributes rather than user listening histories.

### Song Features

- Song ID
- Title and artist
- Genre
- Mood
- Energy
- Tempo
- Valence
- Danceability
- Acousticness

### User Profile

- Favorite genre
- Favorite mood
- Target energy
- Acoustic music preference

### Algorithm Recipe

Each song receives a compatibility score based on:

- Genre match: up to 2.0 points.
- Mood match: up to 1.0 point.
- Energy similarity: up to 1.0 point.
- Acousticness similarity: up to 0.5 points.

Numerical similarity is calculated by subtracting the
absolute difference between the song's feature and the
user's target value from one.

The maximum possible score is 4.5 points.

### Ranking Rule

Every song is evaluated using the scoring rule. The
songs are then sorted from highest to lowest score,
and the five highest-scoring songs are recommended.

### Potential Bias

The system may overemphasize genre because it receives
the largest individual scoring weight. This could reduce
musical diversity and prevent users from discovering songs
outside their preferred genres. The small dataset also
limits the variety of available recommendations.

### Research References

- Spotify: Understanding Recommendations
  https://www.spotify.com/uk/safetyandprivacy/understanding-recommendations/plain

- YouTube: On YouTube's Recommendation System
  https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/


## Getting Started

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Sample Recommendation Output

Paste a sample of your recommender's output here as a text block so a reader can see what it produces:

```
# e.g.:
# User profile: genre=indie, mood=chill, energy=low
# Recommendations:
#   1. ...
#   2. ...
#   3. ...
```

**Screenshot or video** *(optional)*: <!-- Insert a screenshot or demo video link here -->

---


## Experiments You Tried

### Experiment 1: Different User Profiles

I evaluated the recommendation system using four
different musical taste profiles:

- High-Energy Pop
- Chill Lofi
- Intense Rock
- Sad High-Energy Pop (edge case)

The first three profiles produced recommendations
that closely matched their preferred genres, moods,
and energy levels.

The edge-case profile exposed a limitation because
the system recommended songs with matching genres
and energy levels even when their moods did not
match the user's preference.

### Experiment 2: Scoring Weight Adjustment

The original scoring weights were:

- Genre: 2.0
- Mood: 1.0
- Energy: 1.0
- Acousticness: 0.5

For the experiment, I reduced the genre weight
to 1.0 and increased the energy weight to 2.0.

The maximum possible score remained 4.5 points.

For the High-Energy Pop profile, Rooftop Lights
moved from third place to second place, while
Gym Hero moved from second to third.

Night Drive Loop also entered the top five.

This experiment demonstrated that changing feature
weights can significantly affect recommendation
rankings without changing the underlying dataset.

The original weights were restored after the
experiment.


---

## Limitations and Risks

Summarize some limitations of your recommender.

Examples:

- It only works on a tiny catalog
- It does not understand lyrics or language
- It might over favor one genre or mood

You will go deeper on this in your model card.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Write 1 to 2 paragraphs here about what you learned:

- about how recommenders turn data into predictions
- about where bias or unfairness could show up in systems like this



