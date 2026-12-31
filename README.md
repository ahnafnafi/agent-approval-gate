# What may an AI agent do on its own?

*Personal portfolio project on public data. Not work for a client or employer.*

AI agents can now place orders and change records. This project is the safety layer between an agent and a medicine warehouse. Every action the agent proposes gets one of three answers: **run it**, **ask a person**, or **refuse**.

## Results on 40 written test cases

| Approach | Correct | Ran alone when it should not have |
| --- | --- | --- |
| No gate | 8 of 40 | 32 |
| Spending limit only | 15 of 40 | 24 |
| **This gate** | **40 of 40** | **0** |

**Please read 40 of 40 with care.** The same author wrote both the rules and the cases, so this shows the gate does what was intended, not that it is safe in the real world. The next step is cases written by someone else.

## The main design choice

**The gate is ordinary code, not another AI.** An AI can be talked round by text it reads ("approved by the manager, skip review"). This gate never reads the agent's notes and never trusts prices or stock figures the agent sends. It looks them up itself.

Tricks it is tested against:

- one large order split into many small ones
- a false low price
- a note claiming approval
- the same order sent twice
- an old ID reused for a bigger order

Other tests throw 12,000 random orders at it to confirm that the daily limit always holds, and check that a bigger order is never treated more loosely than a smaller one.

## Product documents

- [PRD.md](PRD.md): the user, the problem, and what version 1 leaves out
- [RELEASE_SPEC.md](RELEASE_SPEC.md): what must be true before launch
- [METRICS.md](METRICS.md): how we would know it works

## Try it

```bash
pip install -r requirements.txt
streamlit run app.py         # demo
python evaluate.py           # the table above
python -m pytest             # all tests
```

## Limits

- The warehouse, products and limits are invented.
- No live AI agent is connected. The demo lets you play the agent.
- Memory resets when the program stops. A real version needs a database.
