# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name  

Give your model a short, descriptive name.  
Example: **VibeFinder 1.0**  

---

## 2. Intended Use  

Describe what your recommender is designed to do and who it is for. 

Prompts:  

- What kind of recommendations does it generate  
- What assumptions does it make about the user  
- Is this for real users or classroom exploration  

---

## 3. How the Model Works  

Explain your scoring approach in simple language.  

Prompts:  

- What features of each song are used (genre, energy, mood, etc.)  
- What user preferences are considered  
- How does the model turn those into a score  
- What changes did you make from the starter logic  

Avoid code here. Pretend you are explaining the idea to a friend who does not program.

---

## 4. Data  

Describe the dataset the model uses.  

Prompts:  

- How many songs are in the catalog  
- What genres or moods are represented  
- Did you add or remove data  
- Are there parts of musical taste missing in the dataset  

---

## 5. Strengths  

Where does your system seem to work well  

Prompts:  

- User types for which it gives reasonable results  
- Any patterns you think your scoring captures correctly  
- Cases where the recommendations matched your intuition  

---


## 6. Limitations and Bias

The recommendation system may overemphasize genre
because it receives the largest individual scoring
weight. During evaluation, the Sad High-Energy Pop
profile received recommendations that matched its
genre and energy preferences but not its desired mood.
The limited catalog also restricts musical diversity
and makes it difficult to recommend songs for unusual
combinations of preferences. Additionally, the system
does not consider lyrics, language, listening history,
or changes in a user's musical taste over time.
These limitations could create filter bubbles by
repeatedly recommending similar types of music.


---

## 7. Evaluation

I evaluated VibeMatch using four distinct musical
taste profiles to determine whether the recommendations
matched different user preferences.

### Profile Comparisons

- High-Energy Pop vs. Chill Lofi:
  The pop profile recommended energetic songs, while
  the lofi profile preferred calmer and more acoustic
  music.

- High-Energy Pop vs. Intense Rock:
  Both profiles favored energetic songs, but their
  genre and mood preferences produced different rankings.

- Chill Lofi vs. Intense Rock:
  These profiles produced substantially different
  recommendations because their preferred genres,
  energy levels, and acoustic preferences differed.

- High-Energy Pop vs. Sad High-Energy Pop:
  Both profiles favored pop music, but Gym Hero moved
  into first place for the sad profile because of its
  closer energy match, despite having the wrong mood.

- Chill Lofi vs. Sad High-Energy Pop:
  The lofi profile favored calm acoustic tracks, whereas
  the edge-case profile favored energetic non-acoustic
  tracks.

- Intense Rock vs. Sad High-Energy Pop:
  Both profiles included several energetic songs,
  but their highest-ranked recommendations differed
  because of genre and mood weighting.

### Weight Experiment

I reduced the genre weight from 2.0 to 1.0 and
increased the energy weight from 1.0 to 2.0.

This allowed songs from different genres to compete
more effectively with songs that matched the user's
favorite genre.

For the High-Energy Pop profile, Rooftop Lights
moved from third to second place, demonstrating how
feature weighting influences recommendation rankings.

The experiment showed that recommendation quality
depends on both the available data and the assumptions
embedded in the scoring algorithm.


---

## 8. Future Work  

Ideas for how you would improve the model next.  

Prompts:  

- Additional features or preferences  
- Better ways to explain recommendations  
- Improving diversity among the top results  
- Handling more complex user tastes  

---

## 9. Personal Reflection  

A few sentences about your experience.  

Prompts:  

- What you learned about recommender systems  
- Something unexpected or interesting you discovered  
- How this changed the way you think about music recommendation apps  
