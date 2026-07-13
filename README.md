# 🎵 Music Recommender Simulation

## Project Summary

In this project you will build and explain a small music recommender system.

Your goal is to:

- Represent songs and a user "taste profile" as data
- Design a scoring rule that turns that data into recommendations
- Evaluate what your system gets right and wrong
- Reflect on how this mirrors real world AI recommenders

Replace this paragraph with your own summary of what your version does.

---

## How The System Works

Explain your design in plain language.

Some prompts to answer:

- What features does each `Song` use in your system
  - For example: genre, mood, energy, tempo
We're going to use all except ID and song name: artist,genre,mood,energy,tempo_bpm,valence,danceability,acousticness

- What information does your `UserProfile` store
favorite_genre, favorite_mood, target_tempo, target_danceability, target_energy, target_valence, target_danceability, and target_acousticness.

- How does your `Recommender` compute a score for each song
favorite genre matching gets a +3, favorite_mood matching gets a +2, all other metrics get a + ( 1 * (1-d) ) where d is the absolute difference between the target and songs value. bpm gets a log adjustment then normalized to 0-1 to account for 40-50bpm vs 190-200 bpm being perceived as hugely difference.
The bias here is that genre and mood are greatly prioritized even if the other elements are on point.

- How do you choose which songs to recommend,
after scoring as noted above, the songs with the 3 highest scores are recommneded.

You can include a simple diagram or bullet list if helpful.

---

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
Loading songs...
20 songs loaded.

User profile:

  favorite_genre: pop
  favorite_mood: happy
  target_energy: 0.8
  target_valence: 0.85
  target_danceability: 0.8
  target_acousticness: 0.15
  target_tempo_bpm: 120

Top recommendations:

Sunrise City - Score: 9.91
Because: genre match (+3.0); mood match (+2.0); energy closeness (+0.98); valence closeness (+0.99); danceability closeness (+0.99); acousticness closeness (+0.97); tempo closeness (+0.98)

Gym Hero - Score: 7.52
Because: genre match (+3.0); energy closeness (+0.87); valence closeness (+0.92); danceability closeness (+0.92); acousticness closeness (+0.90); tempo closeness (+0.91)

Rooftop Lights - Score: 6.67
Because: mood match (+2.0); energy closeness (+0.96); valence closeness (+0.96); danceability closeness (+0.98); acousticness closeness (+0.80); tempo closeness (+0.97)

Bass Cathedral - Score: 4.51
Because: energy closeness (+0.85); valence closeness (+0.97); danceability closeness (+0.87); acousticness closeness (+0.88); tempo closeness (+0.94)

Velcro Heart - Score: 4.41
Because: energy closeness (+0.88); valence closeness (+0.87); danceability closeness (+0.95); acousticness closeness (+0.85); tempo closeness (+0.86)
```

```
=== High-Energy Pop ===

User profile:

  favorite_genre: pop
  favorite_mood: happy
  target_energy: 0.85
  target_valence: 0.85
  target_danceability: 0.85
  target_acousticness: 0.1
  target_tempo_bpm: 125

Top recommendations:

Sunrise City - Score: 9.76
Because: genre match (+3.0); mood match (+2.0); energy closeness (+0.97); valence closeness (+0.99); danceability closeness (+0.94); acousticness closeness (+0.92); tempo closeness (+0.94)

Gym Hero - Score: 7.71
Because: genre match (+3.0); energy closeness (+0.92); valence closeness (+0.92); danceability closeness (+0.97); acousticness closeness (+0.95); tempo closeness (+0.95)

Rooftop Lights - Score: 6.58
Because: mood match (+2.0); energy closeness (+0.91); valence closeness (+0.96); danceability closeness (+0.97); acousticness closeness (+0.75); tempo closeness (+0.99)

Bass Cathedral - Score: 4.70
Because: energy closeness (+0.90); valence closeness (+0.97); danceability closeness (+0.92); acousticness closeness (+0.93); tempo closeness (+0.98)

Velcro Heart - Score: 4.32
Because: energy closeness (+0.83); valence closeness (+0.87); danceability closeness (+1.00); acousticness closeness (+0.80); tempo closeness (+0.82)

```

```
=== Chill Lofi ===

User profile:

  favorite_genre: lofi
  favorite_mood: chill
  target_energy: 0.4
  target_valence: 0.6
  target_danceability: 0.6
  target_acousticness: 0.75
  target_tempo_bpm: 78

Top recommendations:

Midnight Coding - Score: 9.88
Because: genre match (+3.0); mood match (+2.0); energy closeness (+0.98); valence closeness (+0.96); danceability closeness (+0.98); acousticness closeness (+0.96); tempo closeness (+1.00)

Library Rain - Score: 9.74
Because: genre match (+3.0); mood match (+2.0); energy closeness (+0.95); valence closeness (+1.00); danceability closeness (+0.98); acousticness closeness (+0.89); tempo closeness (+0.92)

Focus Flow - Score: 7.94
Because: genre match (+3.0); energy closeness (+1.00); valence closeness (+0.99); danceability closeness (+1.00); acousticness closeness (+0.97); tempo closeness (+0.98)

Spacewalk Thoughts - Score: 6.22
Because: mood match (+2.0); energy closeness (+0.88); valence closeness (+0.95); danceability closeness (+0.81); acousticness closeness (+0.83); tempo closeness (+0.75)

Coffee Shop Stories - Score: 4.52
Because: energy closeness (+0.97); valence closeness (+0.89); danceability closeness (+0.94); acousticness closeness (+0.86); tempo closeness (+0.86)


```

```
=== Deep Intense Rock ===

User profile:

  favorite_genre: rock
  favorite_mood: intense
  target_energy: 0.9
  target_valence: 0.5
  target_danceability: 0.65
  target_acousticness: 0.1
  target_tempo_bpm: 150

Top recommendations:

Storm Runner - Score: 9.95
Because: genre match (+3.0); mood match (+2.0); energy closeness (+0.99); valence closeness (+0.98); danceability closeness (+0.99); acousticness closeness (+1.00); tempo closeness (+0.99)

Gym Hero - Score: 6.30
Because: mood match (+2.0); energy closeness (+0.97); valence closeness (+0.73); danceability closeness (+0.77); acousticness closeness (+0.95); tempo closeness (+0.88)

Night Drive Loop - Score: 4.34
Because: energy closeness (+0.85); valence closeness (+0.99); danceability closeness (+0.92); acousticness closeness (+0.88); tempo closeness (+0.70)

Iron Cathedral - Score: 4.19
Because: energy closeness (+0.93); valence closeness (+0.70); danceability closeness (+0.75); acousticness closeness (+0.92); tempo closeness (+0.89)

Sunrise City - Score: 4.13
Because: energy closeness (+0.92); valence closeness (+0.66); danceability closeness (+0.86); acousticness closeness (+0.92); tempo closeness (+0.77)


```

```
=== Adversarial: Conflicting Signals ===

User profile:

  favorite_genre: metal
  favorite_mood: sad
  target_energy: 0.9
  target_valence: 0.1
  target_danceability: 0.9
  target_acousticness: 0.9
  target_tempo_bpm: 150

Top recommendations:

Iron Cathedral - Score: 6.34
Because: genre match (+3.0); energy closeness (+0.93); valence closeness (+0.90); danceability closeness (+0.50); acousticness closeness (+0.12); tempo closeness (+0.89)

Storm Runner - Score: 3.56
Because: energy closeness (+0.99); valence closeness (+0.62); danceability closeness (+0.76); acousticness closeness (+0.20); tempo closeness (+0.99)

Rooftop Lights - Score: 3.34
Because: energy closeness (+0.86); valence closeness (+0.29); danceability closeness (+0.92); acousticness closeness (+0.45); tempo closeness (+0.82)

Night Drive Loop - Score: 3.31
Because: energy closeness (+0.85); valence closeness (+0.61); danceability closeness (+0.83); acousticness closeness (+0.32); tempo closeness (+0.70)

Gym Hero - Score: 3.31
Because: energy closeness (+0.97); valence closeness (+0.33); danceability closeness (+0.98); acousticness closeness (+0.15); tempo closeness (+0.88)
```

**Screenshot or video** *(optional)*: <!-- Insert a screenshot or demo video link here -->

---

## Experiments You Tried

Use this section to document the experiments you ran. For example:
When removing the "Mood" matching portion, the results were not just different, they were wrong. Songs with moods not matching the user's preference were being recommended higher than those with matching moods and similar other metrics to the targets.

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



