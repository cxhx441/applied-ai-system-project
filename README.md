# 🎵 Music Recommender: RAG + Reliability Extension

## Summary

- Recommends songs from a small catalog based on a listener's "taste profile," then explains each recommendation in plain language.
- Extends a plain scoring engine into an applied AI system: explanations are generated and grounded by an LLM (Gemini) using retrieved reference notes, with guardrails so the system never breaks when the LLM does.
- Matters because it demonstrates the difference between an AI feature that just prints raw numbers and one that actively uses retrieved context to generate its response.

---

## Base Project (from Modules 1-3)

The base project for this extension is the Module 3 "Music Recommender Simulation", which was a rule-based recommender. It represents songs and a listener's taste profile as data, computes a hand-designed match score per song (genre/mood exact-match bonuses plus closeness scoring on energy, valence, danceability, acousticness, and tempo), and returns the top-k highest-scoring songs with a plain-text score breakdown. It is a pure scoring engine: no retrieval, no LLM calls, and no error handling beyond what the CSV parser provides.

---

## Architecture Overview

Full diagram: [`diagrams/architecture.mmd`](diagrams/architecture.mmd)

Data flow:

- **Input:** a taste profile (`PROFILES` in `src/main.py`) and the song catalog (`data/songs.csv`).
- **Scoring:** `src/recommender.py` scores every song and returns the top-k matches.
- **Retrieval:** `src/retriever.py` looks up genre/mood reference notes for each recommended song from `data/knowledge.md`.
- **Generation (first profile only):** `src/llm_client.py` sends the top 3 songs (score, scoring reasons, retrieved notes) to Gemini in **one batched call**, asking for a grounded explanation per song.
- **Guardrail:** if the call fails, or a specific song is missing from the response, that song falls back to its plain scoring-breakdown explanation instead of crashing or going blank.
- **Output:** every recommendation (LLM-explained or fallback) is printed to the CLI and logged to `logs/run.log`.

---

## Setup Instructions

1. Create and activate a virtual environment (optional but recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set a Gemini API key (optional, powers the RAG explanations; the app runs fine without one, using fallback text). Get a free key at [aistudio.google.com/apikey](https://aistudio.google.com/apikey), then either export it or add a `.env` file in the repo root:
   ```bash
   # .env
   GEMINI_API_KEY=your-key-here
   ```
4. Run the app:
   ```bash
   python -m src.main
   ```
5. Run tests (covers the original scoring logic only, see Testing Summary):
   ```bash
   pytest
   ```

**Quota note:** the free Gemini tier caps at 5 requests/minute. The app spends its one live call on the first profile only, batching up to `BATCH_SIZE` (3) songs in that call (see `src/main.py`). Every other profile uses the template explanation directly.

---

## Sample Interactions

**1. "High-Energy Pop": Gemini available, batched call succeeds**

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
Because: "Sunrise City" matches both your genre and mood preferences with its catchy pop melodies, polished production, and cheerful vibe built to lift your spirits. It aligns seamlessly with your listening profile, offering exceptionally close matches in valence, energy, danceability, tempo, and acousticness. This makes it an ideal, upbeat recommendation for you.

Gym Hero - Score: 7.71
Because: This song fits your pop genre preference, delivering catchy, accessible melodies with polished production aimed at broad appeal. While it features a forceful, high-energy intense mood built for impact, its musical traits closely align with your target danceability, tempo, acousticness, energy, and valence. It is a great recommendation if you want something dynamic that still matches your audio profile.

Rooftop Lights - Score: 6.58
Because: "Rooftop Lights" perfectly matches your desired happy mood, providing an upbeat and cheerful sound built to lift your spirits. It scores extremely well across your audio profile, showing near-perfect closeness in tempo, danceability, valence, energy, and acousticness. It offers a great feel-good listening option tailored closely to your musical preferences.

Bass Cathedral - Score: 4.70
Because: energy closeness (+0.90); valence closeness (+0.97); danceability closeness (+0.92); acousticness closeness (+0.93); tempo closeness (+0.98)

Velcro Heart - Score: 4.32
Because: energy closeness (+0.83); valence closeness (+0.87); danceability closeness (+1.00); acousticness closeness (+0.80); tempo closeness (+0.82)
```

The first 3 songs (the batch) get real, retrieval-grounded Gemini explanations from a single API call; the rest use the template breakdown.

**2. "Chill Lofi": template-only (outside the one-call budget)**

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
```

A different genre/mood profile produces a completely different top set, and the deterministic template explanation is still readable and useful on its own.

**3. "Adversarial: Conflicting Signals": edge case, unmatchable mood**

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
```

`favorite_mood: "sad"` doesn't exist anywhere in `data/songs.csv`, and the other targets contradict each other (high energy + high acousticness + high danceability + low valence isn't a real combination in the catalog). No song scores well across every feature, and the system still returns a ranked, non-crashing result.

---

## Design Decisions

- **RAG over other required features:** the recommender already produced a plain-text explanation string; grounding that explanation in retrieved genre/mood notes was a natural extension that didn't require redesigning the scoring engine itself.
- **Gemini as the LLM:** started from a working `GeminiClient` template from a prior project, which made integration fast and gave a proven fallback-on-failure pattern to build on.
- **Batch 3 songs into 1 call, instead of 1 call per song:** the free tier caps at 5 requests/minute. Batching turns "1 real explanation per run" into "3 real explanations per run" for the same API cost.
  - Trade-off: only the first profile processed gets any real explanations; every other profile is template-only until a proper per-request budget exists (planned for the agentic phase).
- **Fallback-on-failure, not retry-with-backoff:** a failed or incomplete Gemini response degrades immediately to the deterministic template text.
  - Trade-off: simpler and fully predictable, but doesn't recover calls that might have succeeded after a short wait.
- **Plain genre/mood tag lookup, not semantic retrieval:** every song already has exact genre/mood tags, so a dict lookup is enough with no embedding model or extra dependency needed.
  - Trade-off: can't answer a free-text query yet; relevant once/if the agentic phase adds those.
- **Reliability lives in the running app, not in `pytest`:** the failure modes that matter here (real rate limits, malformed JSON) only show up against the live API. `pytest` verifies the scoring logic; the guardrails are verified by reading `logs/run.log` from real runs (see Testing Summary).

---

## Testing Summary

- **What worked:** built a fake Gemini client (drop-in replacement for `GeminiClient`, no network calls) to verify the batching and fallback logic before spending any real API quota. Confirmed (entirely offline) that the batch call fires exactly once per run and that per-song fallback works correctly.
- **What didn't work initially:** the first version called Gemini once per song. Against the free tier's 5 requests/minute limit, this burned through quota by the 6th call of every run: most of the first profile, and all of the rest, fell back to template text. Real log excerpt:
  ```
  ClientError: 429 RESOURCE_EXHAUSTED ... Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 5
  ```
  This is what drove the switch to one batched call per run.
- **Guardrail behavior, confirmed with real logs** after the batching fix:
  ```
  2026-07-31 21:58:00,387 INFO httpx: HTTP Request: POST .../gemini-flash-latest:generateContent "HTTP/1.1 200 OK"
  2026-07-31 21:58:00,392 INFO __main__: profile='High-Energy Pop' song='Sunrise City' used_fallback=False
  2026-07-31 21:58:00,393 INFO __main__: profile='High-Energy Pop' song='Gym Hero' used_fallback=False
  2026-07-31 21:58:00,393 INFO __main__: profile='High-Energy Pop' song='Rooftop Lights' used_fallback=False
  ```
  One HTTP call produced three distinct, grounded explanations, confirmed by `used_fallback=False` for all three.
- **What was learned:**
  - Gemini's JSON responses sometimes arrive wrapped in ` ```json ` code fences, which have to be stripped before `json.loads`.
  - A missing API key, a rate limit, and a malformed response are three different failure modes, but they can all safely share the same fallback path.

---

## Reflection

The graded reflection on AI collaboration (helpful and flawed suggestions, system limitations) is in [`model_card.md`](model_card.md), not here.
