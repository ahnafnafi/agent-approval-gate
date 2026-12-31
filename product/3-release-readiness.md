# Release readiness for agents

*Practice case. The thresholds are my starting proposals. A client would need to agree to them.*

## Autonomy is earned in steps

| Level | The agent may | To reach it |
| --- | --- | --- |
| 1. Suggest | Show an idea | Answers checked on past cases |
| 2. Shadow | Decide, but nothing runs | Every written case passes |
| 3. Ask | Prepare the action, and a person approves | Four weeks in shadow, with 95% agreement on routine actions |
| 4. Act within limits | Run small, reversible actions | 300 outside cases with no harmful action, and the client signs the limits |

Actions that cannot be undone stay at level 3, however good the agent is.

## Why 300 cases

The demo passes 48 of 48 cases, and 36 of them are risky. That sounds safe, but **36 clean results only show that the true failure rate is probably below 8%.** To claim it is below 1%, about 300 clean cases are needed (95% confidence, if the cases resemble real use).

## Release check today

| Check | Needed | Now |
| --- | --- | --- |
| Written cases correct | All | 48 of 48 |
| Risky actions that ran alone | 0 | 0 of 36 |
| Cases written by outsiders | 300 | **0** |
| Weeks in shadow mode | 4 | **0** |
| Limits signed by the client | Yes | **No** |

**Decision: do not release. Start shadow mode.**

## When something goes wrong

- **Engine or data is down:** nothing runs. The agent waits.
- **One harmful action:** that client drops to level 3 the same day. We find the cause, add it as a test case, and earn level 4 again.
- **Many approvals in under 10 seconds:** people may be clicking without reading. Cut the number of requests before raising any limit.
- **Going back:** set the limit for acting alone to 0. Every action then goes to a person, with no new release.
