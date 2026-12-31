# Release readiness

## Who decides what

| Agent may do alone | Needs a person | Never |
| --- | --- | --- |
| Reorder up to BDT 50,000 | Reorder up to BDT 500,000 | Change a price |
| Transfer up to BDT 100,000 | Any controlled or cold-chain product | Delete a record |
| Put a batch on hold | Release a held batch | Email people outside |
| Ask for a review | Old data, short expiry, unusual size | Edit an expiry date |

Holding a batch is automatic but releasing it is not. Stopping is cheap to undo. Shipping a bad medicine is not.

## Must be true before launch

| Check | Needed | Now |
| --- | --- | --- |
| Risky action run without a person, in written cases | 0 | 0 of 32 |
| Routine action stopped needlessly | under 10% | 0 of 8 |
| Test cases written by someone outside the team | at least 50 | **0, not done** |
| Four weeks in shadow mode | done | **not done** |
| Manager and quality officer sign the limits | done | **not done** |

**Verdict today: not ready to launch.** The code passes its own tests, but nobody else has tried to break it.

## When something goes wrong

- **Gate is down or errors:** nothing runs. The agent waits.
- **Catalogue is out of date:** everything for that product goes to a person.
- **One harmful action gets through:** switch all actions to "ask a person" the same day, find the cause, add it as a test case, then reopen one action at a time.

## Going back

Limits live in `policy.json`. Setting `auto_limit_bdt` to 0 returns every order to a person, with no code change.
