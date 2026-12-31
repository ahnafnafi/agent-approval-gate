# Which research is ready to be a product?

*The results are from my portfolio projects on public or simulated data. The decisions are what I would recommend if a research team brought them to me.*

| Result | Decision | Why |
| --- | --- | --- |
| **Garment productivity model:** error of 8.6 points against 8.7 for the factory's own targets | **Do not ship** | The gap could be chance. The records also look unreliable, so a better model would not help |
| **Medicine forecast:** error of 26% against 29%, and 5 to 7% less stock | **Shadow test** | The gain is real but small, and comes from one pharmacy. First find out what 5% less stock is worth to a client |
| **Hospital readmission:** calling 10% of patients reaches 24% of those who return | **Pilot as a call list only** | It helps a nurse choose who to phone. It must not decide care, and it is weakest for patients over 70 |
| **Machine servicing:** 36% cheaper than a fixed schedule | **Find real data first** | The result is strong, but the engines are simulated |
| **Approval engine:** 48 of 48 cases | **Shadow test** | It passes its own tests, and nobody outside has tried to break it |

## The questions I ask

1. **Better than what?** Compare with what the client does today, not with zero.
2. **What does a wrong answer cost,** and who pays for it?
3. **Would the client act differently** because of this?
4. **Would it still work next month,** on data we have not seen?

## A demo that is 92% accurate

I would not ship on that number. I would ask which 8% it gets wrong. If those are typing errors a person catches in seconds, start a pilot. If they are controlled medicines, it is not a product yet.

## What I would ask research to work on next

**Knowing when the agent is unsure.** A system that asks for help at the right moment can be given more freedom than one that is slightly more accurate but never doubts itself.
