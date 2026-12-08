# Episode 3: "गलती कितनी बड़ी है?" (Loss functions)

**Level:** Basic → Medium | **Same production rules as Ep 2:** reference image, Devanagari dialogue, full heads in frame, no text on the video.

**Learning goals:** by the end, students can:
1. Say what loss means: the gap between prediction and actual.
2. Explain why errors are squared (MSE).
3. Explain why cross-entropy punishes confident wrong answers.

| Concept | In the story |
|---|---|
| Prediction vs actual | Neo guesses how many runs Riya will score |
| Loss | The gap: guess 20, actual 30 → a 10-run mistake |
| Why square (MSE) | +5 and −5 cancel to "zero mistakes"; squaring gives 25 + 25, and the mean is MSE |
| Cross-entropy | Neo says he's "100% sure it won't rain"... and gets soaked. Confident and wrong means the biggest penalty |
| Teaser | "Loss chhota kaise karein?" → the next episode is Gradient Descent (walking down a hill) |

---

## Full version: 13 shots × 8 s (about 1 min 45 s, about 650 credits)

1. NEO: "आज मैं बताऊँगा, रिया कितने रन बनाएगी!" RIYA: "अच्छा? बोलो कितने?"
2. NEO: "बीस रन!" (Riya bats.) RIYA: "मैंने तो तीस बनाए!"
3. GRAD: "अंदाज़ा बीस, असली तीस। दस रन की गलती। इसे कहते हैं loss।"
4. NEO: "एक बार पाँच ज़्यादा, एक बार पाँच कम... कुल गलती ज़ीरो!" RIYA: "ज़ीरो? दोनों बार गलत थे!"
5. GRAD: "इसलिए गलती का square करते हैं। पाँच का square पच्चीस, दोनों बार।"
6. GRAD: "फिर सबका average। यही है mean squared error।"
7. NEO: "Square से बड़ी गलती की सज़ा और बड़ी!" GRAD: "बिल्कुल! दस की गलती, सौ की सज़ा।"
8. (Clouds gather.) NEO: "सौ प्रतिशत पक्का, आज बारिश नहीं होगी!"
9. (Rain pours on Neo.) RIYA: "बहुत ओवर-कॉन्फिडेंट थे, नियो!"
10. GRAD: "हाँ-ना वाले सवालों में cross-entropy loss। पक्का बोलकर गलत, तो बड़ी सज़ा!"
11. NEO (under an umbrella): "अगली बार बोलूँगा, साठ प्रतिशत चांस!" GRAD: "शाबाश! तब सज़ा छोटी।"
12. GRAD: "Loss बताता है गलती कितनी है। Network का काम है loss छोटा करना।"
13. NEO (looking at a hill in the city): "पर loss छोटा कैसे करें?" GRAD: "कल पहाड़ से नीचे उतरेंगे!"

## Short version: 7 shots × 8 s (about 56 s, about 350 credits, fits the current balance)

- **C1** (shots 1–2): NEO: "मेरा अंदाज़ा, रिया बीस रन बनाएगी!" RIYA (after batting): "मैंने तो तीस बनाए!"
- **C2** (shot 3): GRAD: "अंदाज़ा बीस, असली तीस। दस रन की गलती। इसे कहते हैं loss।"
- **C3** (shot 4): NEO: "एक बार पाँच ज़्यादा, एक बार पाँच कम... कुल गलती ज़ीरो!" RIYA: "ज़ीरो? दोनों बार गलत थे!"
- **C4** (shots 5–6): GRAD: "इसलिए गलती का square करके average लेते हैं। यही है mean squared error।"
- **C5** (shots 8–9): NEO: "सौ प्रतिशत पक्का, बारिश नहीं होगी!" (Rain pours.) RIYA: "ओवर-कॉन्फिडेंट नियो!"
- **C6** (shot 10): GRAD: "पक्का बोलकर गलत हुए, तो cross-entropy loss सबसे बड़ी सज़ा देता है!"
- **C7** (shots 12–13): NEO: "पर loss छोटा कैसे करें?" GRAD: "कल पहाड़ से नीचे उतरेंगे!"

---

## Andar ki Baat (description and pinned comment)
- Loss = how far the prediction is from the truth.
- MSE = (1/n) Σ (y − ŷ)². Example: errors +5 and −5 → (25 + 25)/2 = 25, not 0.
- Binary cross-entropy = −[y·log(p) + (1−y)·log(1−p)]. Saying p = 0.99 and being wrong costs much more than saying p = 0.6.

## Quiz
Q1. Guess 8, actual 10: squared error = ? (4)
Q2. Why not just add up the errors? (+ and − cancel out)
Q3. Which is punished more: "99% sure" and wrong, or "60% sure" and wrong? (99% sure)
