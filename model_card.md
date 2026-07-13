# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name
Mick the Mood Man

---

## 2. Intended Use

Describe what your recommender is designed to do and who it is for.

The recommender takes user profile data and tries to recommend the 5 songs from it's data set that the user will like the most. It is for people who want to see how a simple song recommender might work.

---

## 3. How the Model Works

Explain your scoring approach in simple language.
Favorite genre matching gets a +3, favorite_mood matching gets a +2, all other metrics get a + ( 1 * (1-d) ) where d is the absolute difference between the target and songs value. bpm gets a log adjustment then normalized to 0-1 to account for 40-50bpm vs 190-200 bpm being perceived as hugely difference. The sum is the final score. the highest scores get recommended. Mood and genre are weighted the heaviest.
---

## 4. Data

Describe the dataset the model uses.
There are 20 songs in the data set. most have different genres and moods. The CSV started with 10 songs, I had claude make up 10 more. There are certainly many musical tastes missing from the data set including overlapping tastes.

---

## 5. Strengths

Where does your system seem to work well
The recommendations are as good as the user profile is. If the user profile is contradicting, the recommendations will also tend to be all over the place. If the user profile makes sense (someone who like pop and intense music, they will get higher bpm music).

---

## 6. Limitations and Bias

Where the system struggles or behaves unfairly.

1. The data set is small. Many songs are the only one's of those genre so they'll always get recommended.
2. If a genre is only slightly different, no points will be awarded for that.
3. If a user profile want target_energy at 0.5, songs with 0.4 and 0.7 are scored equally for that metric, even if the user would prefer 0.7 to 0.4 (they want more energy rather than less)
4. Uniform weighting on all the metrics assumes that users all equally care about each metric.
5. No artist diversity.

---

## 7. Evaluation

How you checked whether the recommender behaved as expected.

my user profiles were: High-Energy Pop, Chill Lofi,
Deep Intense Rock. I was surprised how closely the songs matched to the user profile preferences. Though this does make sense because the scoring is so straightforward.

**Profile Pairs Compared**

- **High-Energy Pop vs. Chill Lofi:** no shared top songs — Pop favors upbeat, danceable, non-acoustic tracks while Lofi shifts toward mellow, acoustic ones. Makes sense given their near-opposite energy and acousticness targets.
- **High-Energy Pop vs. Deep Intense Rock:** both favor high-energy songs and share a couple of borderline tracks, but Rock still skews toward heavier, lower-valence songs while Pop stays upbeat and danceable. Makes sense since energy targets are similar but genre/mood/valence targets differ.
- **Chill Lofi vs. Deep Intense Rock:** no shared top songs and the biggest contrast of the three — Lofi wants calm, slow, acoustic tracks while Rock wants loud, fast, aggressive ones. Makes sense since these two profiles are near-opposite on almost every feature.

---

## 8. Future Work

Ideas for how you would improve the model next.
1. There should be a way to corelate different genres or moods.
2. preferences for higher target energy vs lower
3. A larger data set
4. adding a bit of randomness so you don't get the same songs/artist more too much.

---

## 9. Personal Reflection

A few sentences about your experience.
Recommender systems are more complicated than I thought. Tweaking them by hand is tedious. When I start to notice spotify recommending me so much of the same stuff, I think I can see why.

I used AI throughout this process to edit the code and the data set. It was helpful in explaining concepts as well. I'm surprised this seemed to make decent recommendations. Next time I'll add a bit of "noise" to the data so the same songs don't get recommended everytime. 

Prompts:

- What you learned about recommender systems
- Something unexpected or interesting you discovered
- How this changed the way you think about music recommendation apps
