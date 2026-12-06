# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name

**VibeMatch 1.0** — an explainable, content-based music recommendation simulator.

## 2. Intended Use

VibeMatch suggests songs from a small catalog based on a user's stated musical tastes. It assumes that the user can specify one favorite genre, one favorite mood, a target energy level, and an acoustic or non-acoustic preference. It is intended for classroom exploration of recommendation algorithms, not production streaming, predictions of real listener satisfaction, or sensitive inferences about users.

## 3. How the Model Works

The system compares each song with the user's taste profile. A genre match earns two points and a mood match earns one point. Energy can earn up to one point depending on how close it is to the requested level, and acousticness can earn up to half a point depending on the acoustic preference. A song can receive a maximum of 4.5 points under the baseline weights. The system ranks all songs from highest to lowest compatibility, returns the top five, and explains each contribution. The starter placeholders were replaced with CSV loading, shared weighted scoring, ranking, and readable explanations for both functional and object-oriented interfaces. No machine learning training is performed.

## 4. Data

The catalog contains 18 songs across 15 genres: the original ten entries and eight additional synthetic song entries. No starter songs were removed. Genres include pop, lofi, rock, jazz, ambient, EDM, gospel, acoustic folk, samba, metal, hip hop, classical, reggae, synthwave, and indie pop. Moods include happy, chill, intense, sad, peaceful, and other labels. Each entry contains an ID, title, artist, genre, mood, energy, tempo, valence, danceability, and acousticness. Only genre, mood, energy, and acousticness contribute to the current score. Lofi has three entries, pop has two, and each remaining genre has one; the catalog is small and not representative of real-world musical tastes. The eight added tracks and their numerical attributes are synthetic, not measurements of actual recordings.

## 5. Strengths

The system produces reasonable top results when the catalog includes songs that closely match a user's stated preferences. Sunrise City ranked first for High-Energy Pop, Library Rain for Chill Lofi, and Storm Runner for Intense Rock. The detailed score contributions make it possible to see why a song ranked highly. The fixed rules also make recommendations reproducible for identical inputs and catalog order.

## 6. Limitations and Bias

Genre receives the largest individual baseline weight, which can favor familiar genres over a listener's requested mood. The Sad High-Energy Pop profile received no sad songs in its top five; the only sad song, Ocean Letters, scored 1.36 because its energy and acousticness differed from the requested values and its genre did not match. Sparse genre and mood coverage limits recommendations for unusual tastes. The system ignores lyrics, language, listening history, and feedback, and could narrow musical discovery through repeated reliance on exact genre matches. Its compatibility scores are not validated probabilities of enjoyment.

## 7. Evaluation

Four profiles were evaluated using the actual 18-song catalog. The comparison focused on the top five results, their feature-level explanations, and whether the results were consistent with the stated preferences. The results below come from executing the supplied code in the AI-assisted verification environment, not from a real-user listening study.

| Profile | Genre | Mood | Target energy | Acoustic preference | Top baseline result |
|---|---|---|---:|---|---|
| High-Energy Pop | pop | happy | 0.80 | No | Sunrise City (4.39) |
| Chill Lofi | lofi | chill | 0.35 | Yes | Library Rain (4.43) |
| Intense Rock | rock | intense | 0.95 | No | Storm Runner (4.41) |
| Sad High-Energy Pop | pop | sad | 0.90 | No | Gym Hero (3.44) |

### Pairwise Profile Comparisons

- **High-Energy Pop vs. Chill Lofi:** The former ranks energetic pop highest; the latter ranks calm, acoustic lofi highest. Their genre, mood, energy, and acoustic preferences differ.
- **High-Energy Pop vs. Intense Rock:** Both favor energetic, non-acoustic music, but Storm Runner leads the rock profile and Sunrise City leads the pop profile because of genre and mood matches.
- **High-Energy Pop vs. Sad High-Energy Pop:** Gym Hero moves ahead of Sunrise City for the edge case after the happy-mood bonus disappears and the energy target increases. Neither track matches the requested sad mood.
- **Chill Lofi vs. Intense Rock:** Their opposing energy and acoustic preferences, plus different genre and mood labels, produce entirely different top-five lists.
- **Chill Lofi vs. Sad High-Energy Pop:** The lofi profile favors calm acoustic tracks, while the edge case favors energetic non-acoustic tracks. Their top-five lists do not overlap.
- **Intense Rock vs. Sad High-Energy Pop:** Their top-five lists contain the same five songs in a different order. The strong energy and non-acoustic preferences create similar candidate sets even though their preferred genre and mood differ.

### Weight Experiment

| Feature | Baseline | Experimental |
|---|---:|---:|
| Genre | 2.0 | 1.0 |
| Mood | 1.0 | 1.0 |
| Energy | 1.0 | 2.0 |
| Acousticness | 0.5 | 0.5 |

The maximum score remained 4.5. For High-Energy Pop, Rooftop Lights moved from third to second, Gym Hero moved from second to third, and Night Drive Loop entered the top five. The change gives energy more influence and allows some songs outside the exact genre to compete more effectively. The sad profile still returned no sad tracks, so the experimental weights did not resolve the mood limitation. This is a sensitivity comparison, not proof of improved real-world accuracy. The original weights are restored after the experiment.

### Actual CLI Output

Command: `python -m src.main`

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

=== Chill Lofi ===
Genre: lofi | Mood: chill | Energy: 0.35 | Acoustic: True
1. Library Rain - Paper Lanterns | Score: 4.43/4.50
   Because: Genre match (+2.00); Mood match (+1.00); Energy similarity (+1.00); Acousticness similarity (+0.43)
2. Midnight Coding - LoRoom | Score: 4.29/4.50
   Because: Genre match (+2.00); Mood match (+1.00); Energy similarity (+0.93); Acousticness similarity (+0.35)
3. Focus Flow - LoRoom | Score: 3.34/4.50
   Because: Genre match (+2.00); Mood mismatch (+0.00); Energy similarity (+0.95); Acousticness similarity (+0.39)
4. Spacewalk Thoughts - Orbit Bloom | Score: 2.39/4.50
   Because: Genre mismatch (+0.00); Mood match (+1.00); Energy similarity (+0.93); Acousticness similarity (+0.46)
5. Coffee Shop Stories - Slow Stereo | Score: 1.43/4.50
   Because: Genre mismatch (+0.00); Mood mismatch (+0.00); Energy similarity (+0.98); Acousticness similarity (+0.45)

=== Intense Rock ===
Genre: rock | Mood: intense | Energy: 0.95 | Acoustic: False
1. Storm Runner - Voltline | Score: 4.41/4.50
   Because: Genre match (+2.00); Mood match (+1.00); Energy similarity (+0.96); Acousticness similarity (+0.45)
2. Gym Hero - Max Pulse | Score: 2.46/4.50
   Because: Genre mismatch (+0.00); Mood match (+1.00); Energy similarity (+0.98); Acousticness similarity (+0.47)
3. Golden Horizon - Solar Avenue | Score: 1.47/4.50
   Because: Genre mismatch (+0.00); Mood mismatch (+0.00); Energy similarity (+0.99); Acousticness similarity (+0.48)
4. Iron Skies - Crimson Engine | Score: 1.46/4.50
   Because: Genre mismatch (+0.00); Mood mismatch (+0.00); Energy similarity (+0.97); Acousticness similarity (+0.48)
5. Sunrise City - Neon Echo | Score: 1.28/4.50
   Because: Genre mismatch (+0.00); Mood mismatch (+0.00); Energy similarity (+0.87); Acousticness similarity (+0.41)

=== Edge Case: Sad High-Energy Pop ===
Genre: pop | Mood: sad | Energy: 0.9 | Acoustic: False
1. Gym Hero - Max Pulse | Score: 3.44/4.50
   Because: Genre match (+2.00); Mood mismatch (+0.00); Energy similarity (+0.97); Acousticness similarity (+0.47)
2. Sunrise City - Neon Echo | Score: 3.33/4.50
   Because: Genre match (+2.00); Mood mismatch (+0.00); Energy similarity (+0.92); Acousticness similarity (+0.41)
3. Storm Runner - Voltline | Score: 1.44/4.50
   Because: Genre mismatch (+0.00); Mood mismatch (+0.00); Energy similarity (+0.99); Acousticness similarity (+0.45)
4. Golden Horizon - Solar Avenue | Score: 1.42/4.50
   Because: Genre mismatch (+0.00); Mood mismatch (+0.00); Energy similarity (+0.94); Acousticness similarity (+0.48)
5. Iron Skies - Crimson Engine | Score: 1.41/4.50
   Because: Genre mismatch (+0.00); Mood mismatch (+0.00); Energy similarity (+0.92); Acousticness similarity (+0.48)

--- EXPERIMENT: genre=1, mood=1, energy=2, acousticness=0.5 ---

=== High-Energy Pop ===
Genre: pop | Mood: happy | Energy: 0.8 | Acoustic: False
1. Sunrise City - Neon Echo | Score: 4.37/4.50
   Because: Genre match (+1.00); Mood match (+1.00); Energy similarity (+1.96); Acousticness similarity (+0.41)
2. Rooftop Lights - Indigo Parade | Score: 3.25/4.50
   Because: Genre mismatch (+0.00); Mood match (+1.00); Energy similarity (+1.92); Acousticness similarity (+0.33)
3. Gym Hero - Max Pulse | Score: 3.22/4.50
   Because: Genre match (+1.00); Mood mismatch (+0.00); Energy similarity (+1.74); Acousticness similarity (+0.47)
4. Night Drive Loop - Neon Echo | Score: 2.29/4.50
   Because: Genre mismatch (+0.00); Mood mismatch (+0.00); Energy similarity (+1.90); Acousticness similarity (+0.39)
5. City Rhythm - Urban Canvas | Score: 2.28/4.50
   Because: Genre mismatch (+0.00); Mood mismatch (+0.00); Energy similarity (+1.86); Acousticness similarity (+0.42)

=== Edge Case: Sad High-Energy Pop ===
Genre: pop | Mood: sad | Energy: 0.9 | Acoustic: False
1. Gym Hero - Max Pulse | Score: 3.42/4.50
   Because: Genre match (+1.00); Mood mismatch (+0.00); Energy similarity (+1.94); Acousticness similarity (+0.47)
2. Sunrise City - Neon Echo | Score: 3.25/4.50
   Because: Genre match (+1.00); Mood mismatch (+0.00); Energy similarity (+1.84); Acousticness similarity (+0.41)
3. Storm Runner - Voltline | Score: 2.43/4.50
   Because: Genre mismatch (+0.00); Mood mismatch (+0.00); Energy similarity (+1.98); Acousticness similarity (+0.45)
4. Golden Horizon - Solar Avenue | Score: 2.36/4.50
   Because: Genre mismatch (+0.00); Mood mismatch (+0.00); Energy similarity (+1.88); Acousticness similarity (+0.48)
5. Iron Skies - Crimson Engine | Score: 2.33/4.50
   Because: Genre mismatch (+0.00); Mood mismatch (+0.00); Energy similarity (+1.84); Acousticness similarity (+0.48)
```

### Automated Verification

The two original pytest tests passed in the AI-assisted verification environment:

```text
tests/test_recommender.py::test_recommend_returns_songs_sorted_by_score PASSED
tests/test_recommender.py::test_explain_recommendation_returns_non_empty_string PASSED
2 passed in 0.03s
```

These tests are limited: the ranking test uses only two songs, already listed with the preferred song first, and the explanation test checks only that a string is nonempty. Further tests of numerical scoring, reversed input order, invalid values, ties, and diversity would improve confidence.

## 8. Future Work

- Expand the catalog and allow multiple preferred genres and moods, including similarity between related labels.
- Let users adjust feature weights and provide a neutral acoustic preference, and introduce diversity-aware ranking to promote discovery.
- Add stronger automated tests and evaluate recommendations using real listener feedback before considering production use.

## 9. Personal Reflection

The biggest learning moment for me was seeing how changing a small number of weights could alter recommendations even when the song catalog stayed the same. AI helped with the design, synthetic data, implementation, and evaluation, but I needed to compare its proposed scoring rules with the starter requirements and inspect the results rather than assume a high score meant a good recommendation. It was interesting to see how a simple weighted algorithm could produce recommendations resembling familiar music apps while still having clear limitations. If I extended the project, I would make the preferences more flexible and evaluate the system with actual listener feedback to better understand recommendation quality and diversity.
