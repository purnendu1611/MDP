# Episode 2: "Chai ka Perfect Taste" (activation functions)

**Length:** about 1 min 45 s | **Shots:** 13 × 8 s | **Level:** Basic → Medium
**Made the same way as Episode 1 v2:** one character reference image, the concept inside the story, dialogue voiced inside each clip, no text on the video.

**Learning goals:** by the end, students can:
1. Say what an activation function does.
2. Tell step, sigmoid and ReLU apart.
3. Explain why non-linearity is needed.

| Concept | In the story |
|---|---|
| Step function | Neo's bulb is only ON or OFF, so the chai gets zero sugar or the whole jar |
| Sigmoid | A dimmer knob on Neo's antenna: the bulb glows smoothly from 0 to 1, giving just the right sugar ("kitna yakeen") |
| ReLU | Cricket runs: never negative. If negative → 0, if positive → as much as it is |
| Non-linearity | Straight sticks can't trace a round kettle; a bendable wire can |

---

**Shot 1.** Morning after the rain, at the rooftop chai stall. Neo proudly holds a kettle.
NEO: "Aaj chai main banaunga!" RIYA: "Cheeni kitni daaloge?"

**Shot 2.** Neo's bulb stays OFF; he adds no sugar. Riya sips and makes a face.
RIYA: "Uff, bilkul pheeki!"

**Shot 3.** Neo's bulb snaps ON; he tips the whole sugar jar in. Grad sips; his eyes go wide.
GRAD: "Arre! Yeh chai hai ya chashni?"

**Shot 4.** Grad explains kindly; Neo flicks his bulb on and off.
GRAD: "Tumhara bulb sirf on ya off hota hai. Yeh hai step function." NEO: "Beech ka option hi nahi!"

**Shot 5.** Grad fits a small dimmer knob on Neo's antenna; the bulb glows dim, then half, then bright.
GRAD: "Yeh hai sigmoid. Zero se ek ke beech, dheere dheere."

**Shot 6.** Neo adds sugar spoon by spoon as his bulb half-glows; Riya sips happily.
RIYA: "Perfect! Na kam, na zyada!" NEO: "Sigmoid wali chai!"

**Shot 7.** Riya thinks it through; Grad nods.
RIYA: "Toh sigmoid haan ya na nahi, kitna batata hai?" GRAD: "Bilkul! Jaise sattar percent pakka."

**Shot 8.** Riya bats on the rooftop; Neo counts runs on his fingers.
GRAD: "Ab ek aur activation, ReLU. Bilkul cricket ke runs jaisa."

**Shot 9.** Neo, scoring.
NEO: "Runs kabhi minus mein nahi jaate!" GRAD: "Haan! Negative toh zero, positive toh jitna hai utna."

**Shot 10.** A playground slide shape on the rooftop: a flat floor, then a ramp going up; a ball rolls flat, then climbs.
GRAD: "Aaj ke bade neural networks zyada tar ReLU use karte hain. Simple aur fast!"

**Shot 11.** Neo tries to copy the outline of the round kettle using only straight wooden sticks; it looks wrong.
NEO: "Seedhi lakdiyon se gol ketli nahi banti!"

**Shot 12.** Grad hands him a bendable wire; Neo bends it and traces the kettle perfectly.
GRAD: "Activation hi woh mod hai. Iske bina hazaar neuron bhi ek seedhi line hain."

**Shot 13.** All three sip chai together, laughing.
RIYA: "Toh activation matlab neuron ka mood!" NEO: "Kal main galti naapna seekhunga!"

---

## Andar ki Baat (description and pinned comment)
- Step: f(z) = 1 if z > 0, else 0
- Sigmoid: σ(z) = 1 / (1 + e^(−z)), output between 0 and 1
- ReLU: f(z) = max(0, z)
- Without a non-linear activation, stacking layers is still just one straight-line (linear) function.

## Quiz
Q1. ReLU(−5) = ? Q2. ReLU(3) = ? Q3. Probability chahiye toh kaunsa activation?
(Answers: 0, 3, Sigmoid)
