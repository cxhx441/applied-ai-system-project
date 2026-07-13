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

**Screenshot or video** *(optional)*: <!-- Insert a screenshot or demo video link here -->

---

## Experiments You Tried

Use this section to document the experiments you ran. For example:

- What happened when you changed the weight on genre from 2.0 to 0.5
- What happened when you added tempo or valence to the score
- How did your system behave for different types of users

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



