# 🎵 Music Recommender Simulation

## Project Summary

Music Recommender Simulation is an AI assisted music recommendation system that builds personalized song suggestions using weighted scoring rather than simple keyword matching. The original project analyzes a user's music preferences, scores songs based on characteristics such as genre, mood, energy, danceability, valence, and tempo, and returns the highest ranked recommendations. For this final version, I expanded the project by adding AI generated explanations, reliability checks, logging, and guardrails to improve transparency and trustworthiness.

---

## Architecture Overview

The Music Recommender Simulation follows a structured workflow from user input to AI generated output. First, the system validates the user's music preferences. If the input is valid, it loads song data from the dataset, scores each song using weighted scoring, ranks the songs, and selects the highest scoring recommendations.

After recommendations are generated, an AI explanation component creates plain language explanations describing why each song was recommended. A reliability checker then evaluates those explanations before they are shown to the user. If an explanation fails validation, the system displays a safe fallback explanation instead. Throughout the process, logging records requests, results, and errors to support debugging and improve reliability.

### Algorithm Recipe

The recommender compares every song to the UserProfile using six weighted features:

* Genre: 25%
* Mood: 13%
* Energy: 16%
* Danceability: 16%
* Valence: 15%
* Tempo: 15%

Genre and mood earn the full amount of their weight when they match the user’s preferences. Energy, danceability, valence, and tempo are scored based on how close each song is to the user’s preferred values. Those six weighted scores are then added together to create one final recommendation score for each song.

After looking over my dataset, I decided to give genre the highest weight because it is one of the strongest indicators of whether a song will match someone’s taste. I gave mood a lower weight because it overlaps with energy and valence, which already describe part of the same feeling. I spread the rest of the weight across the numerical features so the final score would be more balanced and not depend too heavily on just one characteristic.

Choosing Recommendations

After every song has been scored, the recommender sorts the songs from the highest score to the lowest score. The songs with the strongest overall match are recommended to the user first.

### Potential Bias

Because genre has the highest weight, the recommender may favor songs from the user’s preferred genre even when a song from another genre has a similar mood, energy, or overall feel. The small dataset may also limit the variety of recommendations and cause some songs to appear more often than others.

### Recommendation Flow

```mermaid
flowchart TD
    A[User Preferences] --> B[Load songs.csv]
    B --> C[Loop through every song]
    C --> D[Compare song features to user preferences]
    D --> E[Calculate weighted score]
    E --> F[Store score]
    F --> G[Sort songs from highest to lowest score]
    G --> H[Return Top K recommendations]
```

The diagram above illustrates the overall flow of the Music Recommender Simulation from user input through recommendation generation, AI explanation, reliability checking, logging, and final user review.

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

## Sample Interactions

### Example 1 – Happy Pop Listener

**Input**

- Genre: Pop
- Mood: Happy
- Energy: High
- Danceability: High
- Valence: High
- Tempo: 120 BPM

**Output**

```
Top recommendations:

1. Sunrise City (Score: 0.98)
   Because: genre match (+0.25), mood match (+0.13), energy similarity (+0.16), danceability similarity (+0.15), valence similarity (+0.14), tempo similarity (+0.15)

2. Gym Hero (Score: 0.81)
   Because: genre match (+0.25), energy similarity (+0.14), danceability similarity (+0.14), valence similarity (+0.15), tempo similarity (+0.13)

3. Rooftop Lights (Score: 0.72)
   Because: mood match (+0.13), energy similarity (+0.15), danceability similarity (+0.15), valence similarity (+0.15), tempo similarity (+0.14)

4. Groove Machine (Score: 0.59)
   Because: energy similarity (+0.16), danceability similarity (+0.14), valence similarity (+0.15), tempo similarity (+0.14)

5. Pulse Republic (Score: 0.58)
   Because: energy similarity (+0.15), danceability similarity (+0.14), valence similarity (+0.15), tempo similarity (+0.14)
```

### Example 2 – Conflicting Preferences

**Input**

- Genre: Classical
- Mood: Melancholy
- Energy: 0.95
- Danceability: 0.92
- Valence: 0.05
- Tempo: 150 BPM

**Output**

```
1. Elegy for Winter (Score: 0.62)
   Because: genre match (+0.25), mood match (+0.13), energy similarity (+0.06), danceability similarity (+0.08), valence similarity (+0.08), tempo similarity (+0.02)

2. Storm Runner (Score: 0.50)
   Because: energy similarity (+0.15), danceability similarity (+0.12), valence similarity (+0.09), tempo similarity (+0.15)

3. Iron Verdict (Score: 0.49)
   Because: energy similarity (+0.16), danceability similarity (+0.10), valence similarity (+0.09), tempo similarity (+0.15)

4. Gym Hero (Score: 0.48)
   Because: energy similarity (+0.16), danceability similarity (+0.15), valence similarity (+0.04), tempo similarity (+0.12)

5. Pulse Republic (Score: 0.45)
   Because: energy similarity (+0.15), danceability similarity (+0.15), valence similarity (+0.04), tempo similarity (+0.11)
```

### Example 3 – Invalid Input Values

**Input**

- Genre: Pop
- Mood: Happy
- Energy: 1.6 (out of range)
- Danceability: -0.3 (out of range)
- Valence: 0.8
- Tempo: 320 BPM (out of range)

**Output**

```
1. Sunrise City (Score: 0.56)
   Because: genre match (+0.25), mood match (+0.13), energy similarity (+0.04), danceability similarity (+0.00), valence similarity (+0.14), tempo similarity (+0.00)

2. Gym Hero (Score: 0.45)
   Because: genre match (+0.25), energy similarity (+0.05), danceability similarity (+0.00), valence similarity (+0.15), tempo similarity (+0.00)

3. Rooftop Lights (Score: 0.30)
   Because: mood match (+0.13), energy similarity (+0.03), danceability similarity (+0.00), valence similarity (+0.15), tempo similarity (+0.00)

4. Pulse Republic (Score: 0.19)
   Because: energy similarity (+0.04), danceability similarity (+0.00), valence similarity (+0.15), tempo similarity (+0.00)

5. Groove Machine (Score: 0.18)
   Because: energy similarity (+0.03), danceability similarity (+0.00), valence similarity (+0.15), tempo similarity (+0.00)
```

**Screenshot or video** *(optional)*:

![Music Recommender Demo](images/demo.png)

---

## Phase 4 - Stress Test Results

I wanted to see how my recommender would handle situations that weren't perfect, so I tested it with three different edge-case profiles. Each one highlighted a different limitation in the current scoring system.

```
########## EDGE-CASE STRESS TESTS ##########

============================================================
Profile: 1. Conflicting: hype body, sad heart
  {'genre': 'classical', 'mood': 'melancholy', 'energy': 0.95, 'danceability': 0.92, 'valence': 0.05, 'tempo_bpm': 150.0}
============================================================
1. Elegy for Winter (Score: 0.62)
   Because: genre match (+0.25), mood match (+0.13), energy similarity (+0.06), danceability similarity (+0.08), valence similarity (+0.08), tempo similarity (+0.02)

2. Storm Runner (Score: 0.50)
   Because: energy similarity (+0.15), danceability similarity (+0.12), valence similarity (+0.09), tempo similarity (+0.15)

3. Iron Verdict (Score: 0.49)
   Because: energy similarity (+0.16), danceability similarity (+0.10), valence similarity (+0.09), tempo similarity (+0.15)

4. Gym Hero (Score: 0.48)
   Because: energy similarity (+0.16), danceability similarity (+0.15), valence similarity (+0.04), tempo similarity (+0.12)

5. Pulse Republic (Score: 0.45)
   Because: energy similarity (+0.15), danceability similarity (+0.15), valence similarity (+0.04), tempo similarity (+0.11)

============================================================
Profile: 2. Genre that should match but doesn't
  {'genre': 'EDM', 'mood': 'euphoric', 'energy': 0.9, 'danceability': 0.9, 'valence': 0.85, 'tempo_bpm': 128.0}
============================================================
1. Pulse Republic (Score: 0.73)
   Because: mood match (+0.13), energy similarity (+0.16), danceability similarity (+0.16), valence similarity (+0.14), tempo similarity (+0.15)

2. Gym Hero (Score: 0.59)
   Because: energy similarity (+0.16), danceability similarity (+0.16), valence similarity (+0.14), tempo similarity (+0.14)

3. Sunrise City (Score: 0.57)
   Because: energy similarity (+0.15), danceability similarity (+0.14), valence similarity (+0.15), tempo similarity (+0.14)

4. Rooftop Lights (Score: 0.57)
   Because: energy similarity (+0.14), danceability similarity (+0.15), valence similarity (+0.14), tempo similarity (+0.14)

5. Groove Machine (Score: 0.57)
   Because: energy similarity (+0.14), danceability similarity (+0.15), valence similarity (+0.15), tempo similarity (+0.13)

============================================================
Profile: 3. Out-of-range / malformed inputs
  {'genre': 'pop', 'mood': 'happy', 'energy': 1.6, 'danceability': -0.3, 'valence': 0.8, 'tempo_bpm': 320.0}
============================================================
1. Sunrise City (Score: 0.56)
   Because: genre match (+0.25), mood match (+0.13), energy similarity (+0.04), danceability similarity (+0.00), valence similarity (+0.14), tempo similarity (+0.00)

2. Gym Hero (Score: 0.45)
   Because: genre match (+0.25), energy similarity (+0.05), danceability similarity (+0.00), valence similarity (+0.15), tempo similarity (+0.00)

3. Rooftop Lights (Score: 0.30)
   Because: mood match (+0.13), energy similarity (+0.03), danceability similarity (+0.00), valence similarity (+0.15), tempo similarity (+0.00)

4. Pulse Republic (Score: 0.19)
   Because: energy similarity (+0.04), danceability similarity (+0.00), valence similarity (+0.15), tempo similarity (+0.00)

5. Groove Machine (Score: 0.18)
   Because: energy similarity (+0.03), danceability similarity (+0.00), valence similarity (+0.15), tempo similarity (+0.00)
```

## Reliability Evaluation

| Test Input | Evaluation Criteria | Result |
|------------|---------------------|--------|
| Happy Pop Listener | Recommendations closely match the user's stated preferences | Pass |
| Conflicting Preferences | Recommendations remain reasonable despite conflicting user preferences | Pass |
| Invalid Input Values | System handles unrealistic input values without crashing | Pass |

## Testing Summary

I evaluated the recommender using a combination of automated tests, manual testing, and three edge-case user profiles: a happy pop listener, a profile with conflicting preferences, and a profile with invalid input values. Across all of these, the recommender consistently produced ranked recommendations without crashing. The testing also revealed clear areas for improvement, including the recommender's reliance on exact genre matching, its lack of input validation, and the limitations that come from using a small dataset.

## Experiments You Tried

I tested the recommender with a normal user profile along with several edge-case profiles. One profile used conflicting preferences, another used "EDM" to see how the recommender handled similar genres, and another used unrealistic input values to see how the program responded.

I also changed the scoring weights by increasing the importance of energy and lowering the importance of genre. Even though I only changed two weights, several songs moved up or down in the rankings. That showed me how much the scoring weights influence the final recommendations.

---

## Limitations and Risks

One limitation I noticed is that the recommender only recognizes exact genre matches. During testing, "EDM" and "house" were treated as completely different genres even though they're closely related. I also found that the program doesn't validate user input, so unrealistic values still produce recommendations instead of being rejected. Since the dataset is small, the same songs can also show up often across different users.

---

## Reflection

Building this recommender made me realize that recommendation systems aren't nearly as random as they seem. Small decisions, like how much weight you give a feature or how you compare genres, can completely change the results.

AI definitely helped me move through the project faster, but I also learned that I couldn't just accept every suggestion without checking it myself. Running the code, testing different profiles, and verifying the results helped me understand what the recommender was actually doing instead of just trusting the output.