# Characters (original designs)

These descriptions are used **word-for-word** in every video prompt so the characters stay the same across scenes.

## Neo: the learner robot
> A small, round, friendly cartoon robot, sky-blue metal body, big glowing cyan eyes, a single antenna with a yellow bulb on top, short stubby arms, rolls on one wheel. 3D Pixar-like cartoon style.

- Personality: curious, a bit clumsy, asks the questions the audience is thinking.
- Trademark: the antenna bulb **lights up** when Neo understands something ("Bulb jal gaya!").
- Catchphrase: *"Matlab... machine bhi seekh sakti hai?!"*

## Professor Grad: the teacher
> A wise old cartoon owl with round golden glasses, brown and cream feathers, a small maroon bow tie, holds a piece of chalk. 3D Pixar-like cartoon style.

- Personality: calm, funny, explains with chai, cricket and Bollywood examples.
- Catchphrase: *"Simple hai, beta! Step by step chalte hain."*
- Name comes from "Gradient", the hero of Episode 4.

## Riya: the student (the audience's stand-in)
> A cheerful 14-year-old Indian girl with two braided pigtails, a yellow kurta top with blue jeans, a small red backpack, big expressive eyes. 3D Pixar-like cartoon style.

- Personality: smart, practical, connects every idea to real life.
- Catchphrase: *"Arre, yeh toh roz ki baat hai!"*

## Ava: the AI agent (main character of Season 2)
> A friendly floating cartoon AI assistant shaped like a glowing purple sphere with a cute digital face on a screen, two small floating hands, and a tool-belt ring around her with tiny icons (calculator, magnifying glass, calendar). 3D Pixar-like cartoon style.

- Personality: helpful and efficient, but sometimes over-confident (used to teach guardrails).
- Catchphrase: *"Socho, karo, dekho!"* (Think, Act, Observe)

## World
- **The Lab-Classroom**: a colourful rooftop classroom in a busy Indian city, with a chalkboard, a chai stall in the corner and a big window showing the city skyline.
- Look: bright, warm colours; soft 3D cartoon rendering; 16:9 frame.

## Production rules (learned from Episodes 1–2)
- **Write all dialogue in Devanagari** in video prompts (e.g. "फीकी", "चाशनी"). Roman-script Hindi gets English pronunciation from the voice model. Keep only technical words in English (activation, sigmoid).
- **Spell technical terms the way they are said:** ReLU → "रे-लू" (ray-loo). Never write acronyms as bare letters.
- **Framing:** "characters fully inside the frame, entire head and face visible, plenty of headroom" in every prompt.
- Pass the character reference image to every shot; no text burned onto the video; captions go in a separate .srt file.
