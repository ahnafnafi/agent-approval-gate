# How we would know it works

**Main measure:** share of agent actions finished without a person *and* not reversed within 7 days. Counting only automation would reward a reckless gate.

| Measure | Why |
| --- | --- |
| Harmful actions that ran alone | Must stay at 0. One is enough to pause |
| Approvals per manager per day | Shows whether the load really fell |
| Share of approvals rejected | Near 0% means the limits are too tight. Above 30% means the agent is proposing bad actions |
| Time from request to approval | Under 10 seconds suggests nobody is reading |
| Stockouts and expired stock | The reason the agent exists |

**Watch for gaming:** if the main measure rises while expired stock also rises, the agent is ordering too much, safely.

## A fair test

Pick 40 similar products and split them at random: 20 with the agent and gate, 20 as today, for 8 weeks. Compare stockout days and leftover stock. Before starting, work out from past data how small a difference 40 products could show. If that is larger than anything useful, use more products or more weeks.

**Expand** if harmful actions are 0 and stockouts are no worse. **Stop** if any harmful action runs alone, or approvals per manager do not fall.
