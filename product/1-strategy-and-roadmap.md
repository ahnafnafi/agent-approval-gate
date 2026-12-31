# Strategy and roadmap

*Practice case for an invented company that sells AI agents to businesses in Bangladesh. The clients, dates and targets are examples.*

## The bet

Many companies can build an agent that suggests an action. Far fewer can tell a client, with evidence, which actions are safe to leave to it. **The platform should win on trusted autonomy: each month, agents safely do a little more on their own.**

## Who it serves

- **Client operations manager:** wants routine work gone, with no surprises.
- **Our deployment engineer:** wants to set up a new client without writing new code.
- **Client auditor:** wants to know who decided what, and why.

## Roadmap

Each stage starts when the evidence is ready, not on a date.

| Stage | What we build | What must be true before the next stage |
| --- | --- | --- |
| **Now** | One approval engine, client settings in a file, a log of every decision | 300 cases written by outsiders, none slipping through |
| **Next** | Shadow mode, where the agent decides but nothing runs. A weekly report for the client | Two clients, four weeks each. People agree with the agent on at least 95% of routine actions |
| **Later** | Limits that rise when the record is clean and fall after a mistake | A third client goes live using settings only |

## How a new capability gets in

1. **Two clients need it.** One client's request stays a client setting.
2. **It can be checked.** We can write down what a wrong answer looks like.
3. **It can be undone,** or a person approves it first.

## What we will not do

- **Let AI judge its own risk.** It can be talked round by the text it reads.
- **Sell full automation.** We sell a level of autonomy that has been earned.
- **Build a separate version for each client.** It is faster the first time and slower every time after.
