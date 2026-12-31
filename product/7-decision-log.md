# Decision log

*Short records, so that someone who was not in the room can see what was decided, why, and what would change it.*

## 1. The approval engine uses rules, not AI

- **Instead of:** asking a second AI to judge risk.
- **Why:** rules can be read, tested and signed by a client. An AI judge can be persuaded by a note saying "already approved".
- **What we give up:** rules miss risks nobody thought of.
- **Look again if:** more than 1 in 100 reversed actions had passed every rule.

## 2. The engine ignores prices sent by the agent

- **Instead of:** trusting the agent and checking samples.
- **Why:** when I switched this protection off, 3 of 36 risky test actions ran alone.
- **What we give up:** it only works if the client's records are kept up to date, so old records go to a person.
- **Look again if:** old records cause more than 1 in 5 requests to a person.

## 3. Each client gets settings, not its own code

- **Instead of:** a separate version for each client.
- **Why:** four businesses worked with no change to the engine.
- **What we give up:** some requests will be refused or delayed.
- **Look again if:** two clients in a row need changes to the engine.

## 4. Holding is automatic, releasing is not

- **Instead of:** treating both the same way.
- **Why:** stopping something is cheap to undo. Shipping a bad medicine is not.
- **What we give up:** some goods wait longer for a person.
- **Look again if:** waiting causes more harm than the holds prevent.

## 5. Do not release yet

- **Instead of:** launching because every test passed.
- **Why:** the same person wrote the rules and the tests.
- **What we give up:** at least four weeks.
- **Look again when:** outsiders have written 300 cases and shadow mode is finished.
