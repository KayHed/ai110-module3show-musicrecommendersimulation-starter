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

The acoustic target is 1.0 when the user prefers acoustic music and 0.0 otherwise. The maximum possible score is 4.5 points. Tempo, valence, and danceability are loaded but not used in the current scoring algorithm. Scores are compatibility measures, not probabilities.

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

Run these commands from the repository root. A virtual environment is optional.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m src.main
```

On macOS or Linux, activate with `source .venv/bin/activate` instead.

### Running Tests

```bash
python -m pytest -v
```

The two starter tests passed in the AI-assisted verification environment. They check the expected first recommendation on a small catalog and that the explanation is a nonempty string. They do not establish real-world recommendation accuracy.

## Sample Recommendation Output

Actual output from running the supplied implementation with the 18-song catalog in the AI-assisted verification environment:

```text
VibeMatch 1.0 | Loaded songs: 18

--- BASELINE: genre=2, mood=1, energy=1, acousticness=0.5 ---

=== High-Energy Pop ===
Genre: pop | Mood: happy | Energy: 0.8 | Acoustic: False
1. Sunrise City - Neon Echo | Score: 4.39/4.50
   Because: Genre match (+2.00); Mood match (+1.00); Energy similarity (+0.98); Acousticness similarity (+0.41)
2. Gym Hero - Max Pulse | Score: 3.35/4.50
   Because: Genre match (+2.00); Mood mismatch (+0.00); Energy similarity (+0.87); Acousticness similarity (+0.47)
3. Rooftop Lights - Indigo Parade | Score: 2.29/4.50
   Because: Genre mismatch (+0.00); Mood match (+1.00); Energy similarity (+0.96); Acousticness similarity (+0.33)
4. City Rhythm - Urban Canvas | Score: 1.35/4.50
   Because: Genre mismatch (+0.00); Mood mismatch (+0.00); Energy similarity (+0.93); Acousticness similarity (+0.42)
5. Storm Runner - Voltline | Score: 1.34/4.50
   Because: Genre mismatch (+0.00); Mood mismatch (+0.00); Energy similarity (+0.89); Acousticness similarity (+0.45)

```

The complete four-profile evaluation and weight experiment are recorded in the [Model Card](model_card.md).

## Experiments You Tried

Four profiles were evaluated: High-Energy Pop, Chill Lofi, Intense Rock, and Sad High-Energy Pop (an edge case). The first three returned top-ranked tracks matching both genre and mood. The edge-case profile returned no sad tracks in its top five, showing how genre, energy, and acoustic preferences can outweigh mood.

The genre weight was temporarily reduced from 2.0 to 1.0 and the energy weight increased from 1.0 to 2.0. Mood and acousticness stayed at 1.0 and 0.5. For High-Energy Pop, Rooftop Lights rose from third to second, Gym Hero fell from second to third, and Night Drive Loop entered the top five. This may be preferable for a listener who values happy music, but it does not prove better recommendations for everyone. The sad profile still received no sad songs in its top five. The script restores the original weights after the experiment.

## Limitations and Risks

- The catalog contains only 18 songs and 15 genres, with sparse coverage of unusual genre/mood combinations.
- Exact genre and mood matching ignores relationships between similar labels, such as pop and indie pop.
- Fixed feature weights can favor familiar genres and narrow discovery.
- The system does not consider lyrics, language, listening history, or user feedback.
- A low compatibility score does not necessarily mean a listener will dislike a song, and no real-user accuracy has been established.

## Reflection

[**Model Card**](model_card.md)

This project helped me understand how a recommendation system transforms song attributes and user preferences into numerical scores and then ranks the results. A simple weighted algorithm can produce recognizable patterns without training a machine learning model. Separating scoring from ranking and including explanations makes the decision process easier to inspect.

The weight experiment showed me that a ranking reflects the developer's assumptions as well as the available data. I learned that a system can produce mathematically correct scores while still failing to satisfy a particular preference. AI helped develop the implementation and evaluation plan, but reviewing the scoring rules and comparing actual output remains important for detecting these limitations.
