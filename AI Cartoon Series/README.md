# "AI ki Paathshala": a cartoon series on Deep Learning and Agentic AI

**Language:** Hinglish | **Style:** AI-generated cartoon | **Platform:** YouTube (16:9, 1080p delivery)
**Level:** Basic → Medium (no prior knowledge needed; school students to working professionals)

## Format of every episode (about 4–6 minutes)

| Part | Time | What happens |
|---|---|---|
| Hook | 0:00–0:20 | A small funny problem in Riya and Neo's life |
| Story + Concept | 0:20–3:30 | Professor Grad explains it through a desi everyday example |
| "Andar ki Baat" | 3:30–4:30 | The same idea one level deeper (simple maths or a diagram) for medium learners |
| Recap | 4:30–5:00 | 3 key points on screen |
| Quiz | 5:00–5:20 | 2–3 questions; answers in the pinned comment |
| Teaser | last 10 s | A hint of the next episode |

Basic learners can stop after the Recap. Medium learners also get "Andar ki Baat".

## Curriculum (16 episodes)

### Season 1: Deep Learning (Ep 1–8)

| # | Title (Hinglish) | Concept | Level |
|---|---|---|---|
| 1 | Neo aur Neuron ka Raaz | AI vs ML vs DL; a neuron: inputs, weights, bias, activation | Basic |
| 2 | Chai ka Perfect Taste | Activation functions (step, sigmoid, ReLU); why non-linearity is needed | Basic |
| 3 | Galti Kitni Badi Hai? | Loss functions: MSE, cross-entropy; prediction vs actual | Basic |
| 4 | Pahaad se Neeche Utarna | Gradient descent, learning rate, epochs | Basic → Medium |
| 5 | Galti ka Blame Game | Backpropagation, chain rule (intuition first, then simple maths) | Medium |
| 6 | Neo ki Aankhen | CNNs: filters, feature maps, pooling | Medium |
| 7 | Kahani Yaad Rakhna | RNNs, LSTMs, sequences | Medium |
| 8 | Dhyaan Kahan Hai? | Attention and Transformers: how LLMs are built | Medium |

### Season 2: Agentic AI (Ep 9–16)

| # | Title (Hinglish) | Concept | Level |
|---|---|---|---|
| 9 | Jawab Dene se Kaam Karne Tak | Chatbot vs agent; what makes an AI "agentic" | Basic |
| 10 | Ava ka Dimaag | LLM as the brain: prompts, tokens, context window | Basic |
| 11 | Ava ka Toolbox | Tools and function calling (calculator, search, APIs) | Basic → Medium |
| 12 | Socho, Karo, Dekho | The ReAct loop: Think → Act → Observe → repeat | Medium |
| 13 | Ava ki Diary | Memory: short-term, long-term, RAG and vector search | Medium |
| 14 | Bada Kaam, Chhote Steps | Planning, breaking down tasks, self-correction | Medium |
| 15 | Team Agents | Multi-agent systems: roles, an orchestrator, handoffs | Medium |
| 16 | Agent ko Lagaam | Evaluation, guardrails, human-in-the-loop, safety | Medium |

Each episode also gets a companion page: notes, quiz answers, and a small Python/Colab demo for medium learners.

## Production pipeline (per episode)

1. **Script** (Hinglish dialogue + narration), technically reviewed → `scripts/`
2. **Shot list**: 4–10 second scenes, one action per scene, each character described the same way in every scene
3. **Character reference images** generated once and reused in every scene, so the characters look the same everywhere
4. **Generate scenes** (AI video), retake any scene that looks wrong
5. **Voice**: Hinglish narration plus character lines, with captions
6. **Assemble**: music, captions, on-screen text for formulas
7. **YouTube pack**: title, thumbnail, description, chapters, pinned quiz comment

## Budget reality check (vidIQ credits)

- Current balance: **3,150 credits** (3,000 renew each month).
- Default model (MiniMax H3, 768p): about **48 credits per 8-second scene**, about **6 credits per second**.
- One 4-minute episode is about 30 scenes, about **1,450 credits** plus voiceover.
- So the current plan covers about **1–2 episodes per month**. The full 16-episode series needs about 23,000+ credits (about 8 months on the current plan, or extra credits).

Ways to stretch the budget: reuse establishing shots (the classroom, the lab), and show formulas and diagrams as on-screen text and still images rather than generated video.
