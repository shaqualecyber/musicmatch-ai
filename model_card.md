# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name  

TuneMatch

---

## 2. Intended Use  

This recommender suggests songs based on a user's music preferences. It uses things like genre, mood, energy, danceability, valence, and tempo to rank songs. It was built as a classroom project to learn how recommendation systems work, not for real-world music streaming. 

---

## 3. How the Model Works  

The recommender compares the user's preferences to every song in the dataset. Each matching feature adds points to the song's score. Songs with the highest total scores are ranked at the top and returned as recommendations. During this project, I adjusted the scoring weights and tested different user profiles to see how the rankings changed.

---

## 4. Data  

The dataset contains 18 songs with information about genre, mood, energy, danceability, valence, and tempo. It includes several different music styles, but it is still a small dataset. Because of that, some genres only appear once and there isn't a lot of variety. 

---

## 5. Strengths  

The recommender works well when the user's preferences closely match the songs in the dataset. It does a good job combining several features instead of relying on just one. In most of my tests, the top recommendations matched what I expected. 

---

## 6. Evaluation  

I tested my recommender with four different user profiles. I started with a normal user profile to make sure the recommendations looked reasonable. Then I tested a profile with conflicting preferences, one with a genre that should have matched but didn't ("EDM" vs. "house"), and one with invalid input values. I also ran a weight-shift experiment by temporarily increasing the energy weight and lowering the genre weight to see how much the rankings changed.

For each profile, I looked to see whether the recommendations made sense based on the user's preferences and whether any unexpected results appeared. The normal profile produced the strongest matches, while the edge-case profiles exposed some weaknesses in the scoring logic.

The biggest surprise was that the recommender still returned a top recommendation even when the user profile contained conflicting or invalid preferences. I was also surprised that the EDM profile still found the song I expected even though it received no genre points because the code required an exact genre match. One thing that really stood out to me was how much the rankings changed after I only adjusted two weights. It showed me that even small changes to the scoring system can noticeably affect the recommendations.

To compare the results, I looked at how the recommendations changed across the different profiles. The conflicting profile produced lower scores because no song matched every preference. The EDM profile relied more on mood and the numeric features because the genre comparison failed. The invalid input profile still returned recommendations instead of rejecting the input, showing that the program does not currently validate user values. Finally, changing only the weights changed the rankings even though the songs stayed the same. That showed me just how much the weighting system influences the final recommendations.

---

## 7. Future Work  

If I kept working on this project, the first thing I'd improve is the genre matching so it isn't so strict. Right now something like "EDM" won't match "house" even though they're closely related. I'd also add input validation so unrealistic values don't get through and expand the song library to give users more variety in their recommendations.

---

## 8. Personal Reflection  

Working through this project changed the way I think about recommendation systems. Before this, I never really stopped to think about what was happening behind the scenes when an app suggested something I might like. Seeing how a few weighted features could completely change the rankings made me realize how much thought goes into even a simple recommender.

AI saved me a lot of time, especially when I wanted to test different ideas or figure out why something wasn't working. One suggestion that really helped was using a weighted scoring approach instead of matching on a single feature, which made the recommendations feel more balanced because they considered several characteristics at once. Not every suggestion worked out, though. One idea I went with early on relied on exact genre matching, and during testing I discovered that "EDM" and "House" were treated as unrelated genres, which produced weaker recommendations than I expected. Running the tests and verifying the results helped me recognize that limitation instead of accepting the suggestion without question. That experience taught me not to accept every suggestion without checking it first, and going through the code myself helped me understand how everything worked instead of just trusting the answer.

One thing that surprised me was that the recommender could still produce recommendations that felt reasonable even when I intentionally gave it difficult or unrealistic user profiles. It also showed me that small changes, like adjusting the scoring weights or using an exact genre match, could noticeably change the results.

If I continue building this project, I'd like to make the recommendations feel smarter by recognizing similar genres instead of exact matches, validating user input, and expanding the song library. I think those changes would make the recommendations feel more natural while also making the system more reliable.  

---

## Limitations and Biases

Working on this project helped me see where the recommender falls short. Something that stood out during my experiments was how strict the genre matching is. Even though "house" is a type of EDM, my recommender treated them as completely different genres because the names didn't match exactly, which made me realize the recommendations can be affected just by the words someone uses. The recommender also relies on a small dataset, so the recommendations can become repetitive and the same songs tend to show up across different users. Because the weighted scoring system reflects my own design choices, emphasizing genre can influence the recommendations more than other features. Finally, the recommender cannot account for a person's listening history or the way their preferences change over time, since it only uses the information provided in the current user profile. These are all things I'd want to improve if I kept working on this project.

---

## Misuse and Mitigation

Because this recommender was built as a classroom project, one way it could be misused is if someone treated its recommendations as objectively correct instead of as suggestions. The scores come from my own weighting choices and a small dataset, so they reflect how I set the system up rather than a definitive ranking of which songs are best. It could also be misused if it were taken out of its educational context and used as if it were a real music streaming service, which it was never designed to be.

That kind of misuse could be reduced in a few ways. Validating user input would stop unrealistic values from producing misleading results. Clearly stating that the recommendations are suggestions rather than correct answers would help set the right expectations. Explaining why each song was selected, which the recommender already does through its scoring breakdown, also helps users see that the results come from specific features and weights instead of some objective measure of quality.
